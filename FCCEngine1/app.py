from flask import Flask, request, jsonify
from chatbot import chatbot_response
from speech import text_to_speech, voice_to_text

app = Flask(__name__)

@app.route("/")
def home():
    return "Telnyx Chatbot is running!"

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
    """Capture voice, process it, and respond"""
    user_speech = voice_to_text()
    bot_response = chatbot_response(user_speech)
    text_to_speech(bot_response)
    return jsonify({"user_said": user_speech, "bot_response": bot_response})

if __name__ == "__main__":
    app.run(port=5000, debug=True)
