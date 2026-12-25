from gtts import gTTS

# Tamil text
text = "நீங்கள் ஒரு வரி குறியீடு மட்டுமே"

print("Tamil Text:")
print(text)

print("\nGenerating Tamil Voice...")

# Convert text into speech
audio = gTTS(
    text=text,
    lang='ta',
    slow=False
)

# Save audio file
audio.save("tamil_audio.mp3")

print("\nTamil audio generated successfully!")
print("File saved as tamil_audio.mp3")