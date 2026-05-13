import speech_recognition as sr
from gtts import gTTS
import os

def voice_to_text():
    """Convert spoken words to text"""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            return recognizer.recognize_google(audio)
        except sr.UnknownValueError:
            return "Sorry, I couldn't understand that."
        except sr.RequestError:
            return "Speech recognition service is unavailable."

def text_to_speech(text):
    """Convert text to speech and play audio"""
    tts = gTTS(text=text, lang='en')
    tts.save("response.mp3")
    os.system("start response.mp3")  # Change "start" to "afplay" on Mac or "mpg321" on Linux

if __name__ == "__main__":
    user_text = voice_to_text()
    print("You said:", user_text)
    text_to_speech("Hello! How can I assist you?")
