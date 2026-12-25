import streamlit as st
import speech_recognition as sr
import requests
from gtts import gTTS
from io import BytesIO

st.set_page_config(
    page_title="Language Accessibility Tool",
    page_icon="🌍"
)

st.title("🌍 Local Language Accessibility Tool")

st.write(
    "Convert English speech into your preferred "
    "Indian language."
)

# Language selection
languages = {
    "Tamil": "ta",
    "Hindi": "hi",
    "Telugu": "te",
    "Malayalam": "ml"
}

language_name = st.selectbox(
    "Choose your target language",
    list(languages.keys())
)

# Audio upload
uploaded_file = st.file_uploader(
    "Upload your English audio file",
    type=["wav"]
)

if uploaded_file is not None:

    st.audio(uploaded_file)

    if st.button("Translate Audio"):

        try:
            # Speech to Text
            st.write("🎤 Converting speech into text...")

            recognizer = sr.Recognizer()

            with sr.AudioFile(uploaded_file) as source:
                audio_data = recognizer.record(source)

            original_text = recognizer.recognize_google(
                audio_data,
                language="en-US"
            )

            st.subheader("Original English Text")
            st.write(original_text)

            # Translation
            st.write("🌍 Translating...")

            language_code = languages[language_name]

            url = "https://api.mymemory.translated.net/get"

            params = {
                "q": original_text,
                "langpair": f"en|{language_code}"
            }

            response = requests.get(
                url,
                params=params,
                timeout=20
            )

            response.raise_for_status()

            data = response.json()

            if data.get("responseStatus") != 200:
                raise Exception("Translation service failed.")

            translated_text = data["responseData"]["translatedText"]

            st.subheader(f"Translated {language_name} Text")
            st.write(translated_text)

            # Text to Speech
            st.write("🔊 Generating voice...")

            audio = gTTS(
                text=translated_text,
                lang=language_code
            )

            audio_buffer = BytesIO()
            audio.write_to_fp(audio_buffer)

            st.success("Translation completed successfully!")

            st.subheader("Generated Voice")

            st.audio(
                audio_buffer.getvalue(),
                format="audio/mp3"
            )

        except sr.UnknownValueError:
            st.error("Could not understand the audio.")

        except sr.RequestError:
            st.error("Speech recognition service unavailable.")

        except Exception as e:
            st.error(f"An error occurred: {e}")