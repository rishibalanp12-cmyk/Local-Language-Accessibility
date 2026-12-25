import speech_recognition as sr

# Create a recognizer object
recognizer = sr.Recognizer()

# Load the audio file
audio_file = "sample.wav"

try:

    # Read the audio file
    with sr.AudioFile(audio_file) as source:

        print("Reading audio file...")

        audio_data = recognizer.record(source)

    # Convert speech into text
    print("Converting speech into text...")

    text = recognizer.recognize_google(
        audio_data,
        language="en-US"
    )

    # Display the result
    print("\nRecognized Text:")
    print(text)

except sr.UnknownValueError:

    print("Sorry! Could not understand the audio.")

except sr.RequestError:

    print("Speech recognition service is unavailable.")

except FileNotFoundError:

    print("Audio file not found. Check the file name.")
