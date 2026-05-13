import requests

BASE_URL = "http://127.0.0.1:5000"

# Test chatbot response
response = requests.post(f"{BASE_URL}/chat", json={"message": "What programs does FCC offer?"})
print("Chatbot response:", response.json())

# Test Voice-to-Text and Text-to-Speech
response = requests.get(f"{BASE_URL}/voice")
print("Voice Response:", response.json())
