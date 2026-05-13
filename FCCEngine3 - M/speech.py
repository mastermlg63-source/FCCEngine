import openai
import speech_recognition as sr
import os
import sys
import glob
import time
import subprocess
from mutagen.mp3 import MP3

# 🔹 Set OpenAI API Key
OPENAI_API_KEY = None
  # Replace this with your actual API key

# 🔹 Available Voices (Descriptions for Programmers)
"""
Voice Options:
- "alloy"   -> Balanced and clear voice (Default)
- "echo"    -> Soft and resonant
- "fable"   -> Storyteller-like with warmth
- "onyx"    -> Deep and commanding
- "nova"    -> Crisp and engaging
- "shimmer" -> High-pitched and energetic
"""
SELECTED_VOICE = "alloy"  # ✅ Change this to set the voice

# 🔹 OpenAI Client Initialization
client = openai.OpenAI(api_key=OPENAI_API_KEY)

# 🔹 Delete old response files on startup
def delete_old_responses():
    files = glob.glob("response_*.mp3")
    for file in files:
        try:
            os.remove(file)
        except PermissionError:
            print(f"⚠️ File in use, will retry later: {file}")

delete_old_responses()  # ✅ Run at startup

# 🔹 Track response count to generate unique filenames
response_counter = 0

# 🔹 Exit phrases for shutdown
EXIT_PHRASES = ["goodbye", "thank you", "bye", "exit", "quit"]

def text_to_speech(text):
    """Generate and play speech using OpenAI TTS with proper delay handling."""
    global response_counter
    response_counter += 1
    audio_filename = f"response_{response_counter}.mp3"

    response = client.audio.speech.create(
        model="tts-1",
        voice=SELECTED_VOICE,
        input=text
    )

    with open(audio_filename, "wb") as f:
        for chunk in response.iter_bytes():
            f.write(chunk)

    # ✅ Get exact duration before playing
    audio_length = get_audio_duration(audio_filename)

    # ✅ Play audio with subprocess to ensure it's fully played before continuing
    if sys.platform == "win32":
        subprocess.run(["start", audio_filename], shell=True)
    elif sys.platform == "darwin":
        subprocess.run(["afplay", audio_filename])
    else:
        subprocess.run(["mpg321", audio_filename])

    # ✅ Prevents early listening
    time.sleep(audio_length + 0.5)

def get_audio_duration(filename):
    """Get the duration of an audio file (in seconds) for dynamic delay."""
    try:
        audio = MP3(filename)
        return audio.info.length
    except Exception as e:
        print(f"⚠️ Error reading audio file: {e}")
        return 2  # Default to 2 seconds if unknown
    
def voice_to_text():
    """Convert speech to text using Google Speech Recognition and immediately shut down on exit phrases."""
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)  # ✅ Improve sensitivity
        print("🎤 Listening... (Say 'goodbye' to exit)")

        try:
            # ✅ Ensure the user has enough time to respond
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=12)

            text = recognizer.recognize_google(audio).lower().strip()
            print(f"DEBUG: Recognized text -> {text}")

            # ✅ Instant Shutdown If Exit Command Detected
            if any(phrase in text for phrase in EXIT_PHRASES):
                print(f"✅ Exit command detected -> {text}")
                text_to_speech("You're welcome! Have a great day.")  # ✅ Longer farewell message
                time.sleep(2)  # ✅ Small buffer to allow playback before exit
                sys.exit(0)  # ✅ Then exits immediately

            return text

        except sr.WaitTimeoutError:
            print("⏳ No speech detected, waiting again...")
            return voice_to_text()  # ✅ Retry instead of skipping

        except sr.UnknownValueError:
            print("🤷 Couldn't understand, please repeat.")
            return ""

        except sr.RequestError:
            return "Speech recognition service is unavailable."

        except sr.WaitTimeoutError:
            print("⏳ No speech detected, waiting again...")
            return voice_to_text()  # ✅ Retry instead of skipping

        except sr.UnknownValueError:
            print("🤷 Couldn't understand, please repeat.")
            return ""

        except sr.RequestError:
            return "Speech recognition service is unavailable."

if __name__ == "__main__":
    print(f"\n🚀 FCCEngine3-M Speech System is running with '{SELECTED_VOICE}' voice...")

    # ✅ Shorter intro delay to prevent cutoffs
    time.sleep(1)  
    text_to_speech("Hello! I am FCCEngine3-M. How can I assist you today?")
    
    while True:
        user_text = voice_to_text()
        if not user_text:
            continue  # ✅ Ignore empty responses
        text_to_speech(user_text)
