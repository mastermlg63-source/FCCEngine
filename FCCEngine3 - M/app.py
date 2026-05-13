from flask import Flask, request, jsonify
from chatbot import chatbot_response
from speech import text_to_speech, voice_to_text
import threading
import time
import sys

app = Flask(__name__)

def chatbot_introduction():
    """Plays a clear introduction message before starting the conversation."""
    intro_message = ("Hello, I am FCCEngine3-M, your AI assistant for Futures Canadian College (FCC). "
                     "How can I assist you today? You may end the conversation anytime by saying 'goodbye' or 'thank you for your help.'")

    text_to_speech(intro_message)  # ✅ Plays introduction  
    time.sleep(1)  # ✅ Shorter delay to prevent voice cutoffs

@app.route("/")
def home():
    return "FCCEngine3-M Chatbot is running!"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_input = data.get("message", "")

    if not user_input:
        return jsonify({"error": "Message is required"}), 400

    response = chatbot_response(user_input)
    return jsonify({"response": response})

@app.route("/voice", methods=["GET"])
def voice():
    """Manually trigger voice mode via API (not needed for auto-start)."""
    threading.Thread(target=start_voice_recognition, daemon=True).start()
    return jsonify({"message": "Voice recognition started"})

def start_voice_recognition():
    """Ensure voice recognition runs immediately."""
    print("🤖 FCCEngine3-M: Voice recognition starting...")
    chatbot_introduction()  # ✅ Plays introduction before listening

    while True:
        print("🎤 Listening... (Say 'goodbye' to exit)")
        user_speech = voice_to_text()
        
        if user_speech.lower() in ["goodbye", "thank you", "bye", "exit"]:
            text_to_speech("Goodbye! Have a great day.")
            print("🤖 FCCEngine3-M: Conversation ended.")
            time.sleep(1)  # ✅ Short pause before shutting down
            sys.exit(0)  # ✅ Properly kills the process

        bot_response = chatbot_response(user_speech)
        text_to_speech(bot_response)

if __name__ == "__main__":
    print("🚀 FCCEngine3-M is starting...")
    voice_thread = threading.Thread(target=start_voice_recognition, daemon=True)
    voice_thread.start()
    app.run(port=5000)
