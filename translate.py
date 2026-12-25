import requests

text = "You are just a line of code"

url = "https://api.mymemory.translated.net/get"

params = {
    "q": text,
    "langpair": "en|ta"
}

try:
    print("Original English Text:")
    print(text)

    print("\nTranslating...")

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()
    translated_text = data["responseData"]["translatedText"]

    print("\nTranslated Tamil Text:")
    print(translated_text)

except Exception as e:
    print("\nTranslation Error:", e)