# 🌍 Local Language Accessibility Tool

Speak or upload English audio and get it back as text and speech in an Indian language.

## Features

- **Audio File Translation:** upload a WAV file, see the English text and the translation, and play the translated speech.
- **Live Voice Translation:** speak into your microphone and get the transcription, translation and spoken output a few seconds later.
- **Target languages:** Tamil, Hindi, Telugu and Malayalam.

## How it works

| Step | Audio File mode | Live Voice mode |
|---|---|---|
| Speech to text | Google speech recognition (SpeechRecognition) | faster-whisper `base` model, on your computer |
| Translation | MyMemory API | MyMemory API |
| Text to speech | gTTS | gTTS |
| Audio capture | File upload | streamlit-webrtc |

## Requirements

- Python 3.10 (developed with 3.10.11 on Windows)
- An internet connection
- A microphone for live mode (headphones recommended)

## Installation

```powershell
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

```powershell
streamlit run home.py
```

Open http://localhost:8501 and pick a mode from the sidebar. The first use of live mode downloads the Whisper model, so it takes longer.

## Project structure

| File | Purpose |
|---|---|
| `home.py` | Start here. Sidebar menu for the two modes |
| `app.py` | Audio File Translation page |
| `live_translation.py` | Live Voice Translation page |
| `main.py` | Command-line version |
| `speech_to_text.py` | Speech recognition script |
| `translate.py` | Translation script |
| `text_to_speech.py` | Text-to-speech script |

## Troubleshooting

**Microphone connects but no text appears:** run `python -m pip show cryptography`. This project's aiortc 1.15.0 does not complete the WebRTC handshake with `cryptography` 51, so keep it below 51:

```powershell
python -m pip install "cryptography<51"
```

## Limitations

- Live mode processes speech in 4-second pieces, so sentences can be split and translations may sound odd.
- Live mode expects English speech.
- Names and non-English words may be misheard.
- MyMemory has usage limits.

## Privacy

Uploaded audio is sent to Google for recognition. In live mode, speech is transcribed on your computer, but the text is sent to MyMemory and the translation to Google's text-to-speech service. Do not use it for confidential conversations.
