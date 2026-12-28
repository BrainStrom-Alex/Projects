from pypdf import PdfReader
import requests


url = "https://speech.eist.app/v1/audio/speech"
reader = PdfReader("01jp.pdf")

text = reader.pages[0].extract_text()

response = requests.get("https://speech.eist.app/v1/voices")
print(response.json())

headers = {
    "Authorization": "Bearer sk-eist-bSSoTyHwsaprpvRVaEBDaGAjk--WGfcdUsg8PWH6xXE",
    "Content-Type": "application/json"
}

data = {
    "model": "eist-1",
    "input": text,
    "voice": "af_bella",
    "response_format": "mp3"
}

response1 = requests.post(url, headers=headers, json=data)
print(response1.status_code)

with open("audio1.mp3", "wb") as file:
    file.write(response1.content)