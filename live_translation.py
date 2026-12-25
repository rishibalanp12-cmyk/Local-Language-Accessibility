import io
import queue
import time

import av
import numpy as np
import requests
import streamlit as st
from faster_whisper import WhisperModel
from gtts import gTTS
from streamlit_webrtc import webrtc_streamer


# Page configuration
st.set_page_config(
    page_title="Live Voice Translation",
    page_icon="🎤"
)

st.title("🎤 Live Voice Translation")

st.write("Speak in English and hear it in your chosen language.")


# Languages shown in the dropdown, with their codes
LANGUAGES = {
    "Tamil": "ta",
    "Hindi": "hi",
    "Telugu": "te",
    "Malayalam": "ml"
}

language_name = st.selectbox("Translate into", list(LANGUAGES))
language_code = LANGUAGES[language_name]


# Load Whisper model
@st.cache_resource
def load_model():
    return WhisperModel("base", device="cpu", compute_type="int8")


with st.spinner("Loading speech recognition model..."):
    model = load_model()


# Translate English text using MyMemory (returns None if it fails)
def translate_text(text, target_language):
    try:
        response = requests.get(
            "https://api.mymemory.translated.net/get",
            params={"q": text, "langpair": f"en|{target_language}"},
            timeout=10
        )
        response.raise_for_status()
        data = response.json()

        if str(data.get("responseStatus")) != "200":
            return None

        return data["responseData"]["translatedText"]

    except (requests.RequestException, ValueError):
        return None


# Turn text into speech. Returns the MP3 and its length in seconds
def make_speech(text, language):
    try:
        buffer = io.BytesIO()
        gTTS(text=text, lang=language).write_to_fp(buffer)
        mp3 = buffer.getvalue()

        with av.open(io.BytesIO(mp3)) as container:
            seconds = sum(
                f.samples / f.sample_rate
                for f in container.decode(audio=0)
            )

        return mp3, seconds

    except Exception as error:
        st.toast(f"Speech generation failed: {error}")
        return None


# Audio processor
class AudioProcessor:

    def __init__(self):
        self.audio_queue = queue.Queue()
        self.audio_buffer = []

        self.resampler = av.AudioResampler(
            format="s16",
            layout="mono",
            rate=16000
        )

    def recv(self, frame):

        for audio_frame in self.resampler.resample(frame):
            audio = audio_frame.to_ndarray().reshape(-1)
            audio = audio.astype(np.float32) / 32768.0
            self.audio_buffer.append(audio)

        total_samples = sum(len(chunk) for chunk in self.audio_buffer)

        # Process every 4 seconds
        if total_samples >= 64000:
            self.audio_queue.put(np.concatenate(self.audio_buffer))
            self.audio_buffer = []

        return frame


# Start microphone
ctx = webrtc_streamer(
    key="live-microphone",
    audio_processor_factory=AudioProcessor,
    media_stream_constraints={"audio": True, "video": False},
    audio_html_attrs={"autoPlay": True, "controls": False, "muted": True},
    async_processing=False
)


if not ctx.state.playing:
    st.info("Click START to activate your microphone.")

elif ctx.audio_processor is not None:

    processor = ctx.audio_processor

    st.subheader("Live English Transcription")
    english_area = st.empty()

    st.subheader(f"{language_name} Translation")
    translation_area = st.empty()

    player = st.empty()

    english_lines = []
    translated_lines = []
    waiting_clips = []
    busy_until = 0
    clip_number = 0

    while ctx.state.playing:

        # Play the next clip only after the previous one has finished
        if waiting_clips and time.time() >= busy_until:
            mp3, seconds = waiting_clips.pop(0)
            clip_number += 1

            # The extra empty bytes make every clip unique
            player.audio(
                mp3 + b"\0" * clip_number,
                format="audio/mp3",
                autoplay=True
            )
            busy_until = time.time() + seconds + 0.5

        try:
            audio_chunk = processor.audio_queue.get(timeout=0.5)
        except queue.Empty:
            continue

        segments, info = model.transcribe(
            audio_chunk,
            language="en",
            vad_filter=True
        )

        text = " ".join(segment.text.strip() for segment in segments).strip()

        if not text:
            continue

        english_lines.append(text)
        english_area.write(" ".join(english_lines))

        translated = translate_text(text, language_code)

        # Skip results that are empty or contain only punctuation
        if not translated or not any(char.isalnum() for char in translated):
            st.toast(f"No {language_name} translation for: {text}")
            continue

        translated_lines.append(translated)
        translation_area.write(" ".join(translated_lines))

        clip = make_speech(translated, language_code)

        if clip:
            waiting_clips.append(clip)