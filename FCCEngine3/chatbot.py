import json
import openai
import os

# Load FAQs from JSON file
def load_faqs():
    with open("faqs.json", "r", encoding="utf-8") as file:
        return json.load(file)

faqs = load_faqs()

# 🔹 Set Your OpenAI API Key Here
OPENAI_API_KEY = None

def chatbot_introduction():
    return ("Hello, I am FCCEngine3, your AI assistant for Futures Canadian College (FCC). "
            "How can I assist you today? You may end the conversation anytime by saying 'goodbye' or 'thank you for your help.'")

# Track conversation history
conversation_history = []

# Define exit phrases that will stop the conversation
exit_phrases = ["thank you", "thanks for your help", "goodbye", "bye", "see you", "exit", "quit"]

def chatbot_response(user_input):
    """Keep the chatbot active until the user explicitly ends the conversation."""
    global conversation_history

    # Check if the user is trying to end the conversation
    if any(phrase in user_input.lower() for phrase in exit_phrases):
        return "You're welcome! Have a great day."

    try:
        client = openai.OpenAI(api_key=OPENAI_API_KEY)

        # Append user message to conversation history
        conversation_history.append({"role": "user", "content": user_input})

        # Keep only the last 6 messages for better flow
        if len(conversation_history) > 6:
            conversation_history = conversation_history[-6:]

        # Prepare system message with FAQ knowledge
        system_message = {
            "role": "system",
            "content": "You are FCCEngine3, a chatbot assisting users with FCC inquiries. Your goal is to answer questions clearly and maintain a smooth conversation. Here are some FAQs:\n" + json.dumps(faqs, indent=2)
        }

        # Send message history to OpenAI
        messages = [system_message] + conversation_history

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=messages
        )

        bot_reply = response.choices[0].message.content.strip()

        # Store bot response in history
        conversation_history.append({"role": "assistant", "content": bot_reply})

        return bot_reply

    except openai.OpenAIError:
        return "I'm sorry, but I'm unable to process requests at the moment. Please contact FCC at (905) 412-3007."

if __name__ == "__main__":
    print(chatbot_introduction())
    while True:
        user_input = input("You: ").strip().lower()
        
        # Check for exit phrases
        if any(phrase in user_input for phrase in exit_phrases):
            print("Bot: You're welcome! Have a great day.")
            break  # Exit the loop

        print("Bot:", chatbot_response(user_input))
