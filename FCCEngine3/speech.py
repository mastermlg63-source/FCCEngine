import speech_recognition as sr
from gtts import gTTS
import os
import glob
import threading
import time
import signal
import platform
import sys
from mutagen.mp3 import MP3

response_counter = 0
stop_cleanup = False
exit_phrases = ["goodbye", "thank you", "bye", "exit", "quit"]

def voice_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio).lower().strip()
            print(f"DEBUG: Recognized text -> {text}")

            if any(phrase in text for phrase in exit_phrases):
                print(f"✅ Exit command detected -> {text}")
                text_to_speech("Goodbye!")  # ✅ Bot says "Goodbye!"
                sys.exit(0)  # ✅ Then exit after audio plays

            return text
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            return "Speech recognition service is unavailable."

def start_voice_recognition():
    """✅ Listens for speech and immediately shuts down if exit command is detected."""
    print("🎤 Listening... (Say 'goodbye' to exit)")
    return voice_to_text()  # ✅ Directly returns the recognized speech

def text_to_speech(text):
    global response_counter
    response_filename = f"response_{response_counter}.mp3"
    response_counter += 1
    tts = gTTS(text=text, lang='en')
    tts.save(response_filename)
    play_audio(response_filename)
    time.sleep(get_audio_duration(response_filename) + 0.5)

def play_audio(response_filename):
    if platform.system() == "Windows":
        os.system(f"start {response_filename}")
    elif platform.system() == "Darwin":
        os.system(f"afplay {response_filename}")
    else:
        os.system(f"mpg321 {response_filename}")

def get_audio_duration(filename):
    try:
        audio = MP3(filename)
        return audio.info.length
    except Exception as e:
        print(f"⚠️ Error reading audio file: {e}")
        return 2

def delete_old_responses():
    global stop_cleanup
    while not stop_cleanup:
        time.sleep(60)
        files = glob.glob("response_*.mp3")
        for file in files:
            try:
                os.remove(file)
            except PermissionError:
                print(f"⚠️ File in use, will retry later: {file}")

def force_delete_responses():
    files = glob.glob("response_*.mp3")
    for file in files:
        try:
            os.remove(file)
        except PermissionError:
            pass
    print("🗑️ All response files deleted.")

# ✅ Start background cleanup thread
cleanup_thread = threading.Thread(target=delete_old_responses, daemon=True)
cleanup_thread.start()

if __name__ == "__main__":
    print("🚀 FCCEngine3 is starting...")
    while True:
        user_text = start_voice_recognition()
        if not user_text:
            continue  # ✅ Ignore empty responses
        text_to_speech(user_text)