from flask import Flask, request, jsonify
from chatbot import chatbot_response
from speech import text_to_speech, voice_to_text
import threading
import time

app = Flask(__name__)

@app.route("/")
def home():
    return "FCCEngine3 Chatbot is running!"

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
    time.sleep(2)  # Short delay before greeting

    print("🤖 FCCEngine3: Voice recognition starting...")
    text_to_speech("Hello! I am FCCEngine3. How can I assist you today?")
    
    while True:
        print("🎤 Listening... (Say 'goodbye' to exit)")
        user_speech = voice_to_text()
        
        if user_speech.lower() in ["goodbye", "thank you", "bye", "exit"]:
            text_to_speech("Goodbye! Have a great day.")
            print("🤖 FCCEngine3: Conversation ended.")
            break

        bot_response = chatbot_response(user_speech)
        text_to_speech(bot_response)


if __name__ == "__main__":
    print("🚀 FCCEngine3 is starting...")

    # Start voice recognition in its own thread
    voice_thread = threading.Thread(target=start_voice_recognition, daemon=True)
    voice_thread.start()

    # Start Flask without debug mode to prevent auto-restarts breaking threads
    app.run(port=5000)
