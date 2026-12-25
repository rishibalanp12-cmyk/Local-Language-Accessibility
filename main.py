import speech_recognition as sr
import requests
from gtts import gTTS

# Step 1: Speech to Text

recognizer = sr.Recognizer()

audio_file = "sample.wav"

print("Reading audio...")

with sr.AudioFile(audio_file) as source:
    audio_data = recognizer.record(source)

text = recognizer.recognize_google(
    audio_data,
    language="en-US"
)

print("\nOriginal English Text:")
print(text)


# Step 2: Language Selection

print("\nChoose Target Language:")
print("1. Tamil")
print("2. Hindi")
print("3. Telugu")
print("4. Malayalam")

choice = input("\nEnter your choice (1-4): ")

languages = {
    "1": ("ta", "Tamil"),
    "2": ("hi", "Hindi"),
    "3": ("te", "Telugu"),
    "4": ("ml", "Malayalam")
}

if choice not in languages:
    print("Invalid language choice!")
    exit()

language_code, language_name = languages[choice]


# Step 3: Translation

print("\nTranslating into", language_name, "...")

url = "https://api.mymemory.translated.net/get"

params = {
    "q": text,
    "langpair": f"en|{language_code}"
}

response = requests.get(url, params=params, timeout=20)
response.raise_for_status()

data = response.json()

if data.get("responseStatus") != 200:
    raise Exception("Translation service failed.")

translated_text = data["responseData"]["translatedText"]

print("\nTranslated Text:")
print(translated_text)


# Step 4: Text to Speech

print("\nGenerating Voice...")

audio = gTTS(
    text=translated_text,
    lang=language_code
)

output_file = f"translated_audio_{language_code}.mp3"

audio.save(output_file)

print("\nSUCCESS!")
print("Translation:", translated_text)
print("Audio saved as:", output_file)