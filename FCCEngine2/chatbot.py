import json
import openai
import os

# Load FAQs from JSON file
def load_faqs():
    with open("faqs.json", "r", encoding="utf-8") as file:
        return json.load(file)

faqs = load_faqs()
faq_content = "\n".join([f"{q}: {a}" for q, a in faqs.items()])  # Convert FAQ to readable format

# 🔹 Directly Set Your OpenAI API Key Here
openai.api_key = None

def chatbot_introduction():
    return ("Hello, I am FCCEngine2, a chatbot designed to assist you with any queries you may have. "
            "If you may, please state your name and your issue, and I will help you out!")

conversation_history = []  # Stores previous interactions

def chatbot_response(user_input):
    """Generate a response using FAQ knowledge and GPT-4o with memory retention."""
    
    global conversation_history

    try:
        client = openai.OpenAI(api_key=openai.api_key)

        # Append user message to conversation history
        conversation_history.append({"role": "user", "content": user_input})

        # Keep only the last 6 messages for context (to avoid long history overload)
        if len(conversation_history) > 6:
            conversation_history = conversation_history[-6:]

        # Prepare system message with FAQ data and conversation memory
        system_message = {
            "role": "system",
            "content": (
                "You are FCCEngine2, a chatbot assisting users with Futures Canadian College (FCC) inquiries. "
                "Your responses should be **concise but informative (4-5 sentences max)**. "
                "If a user asks for more details, provide additional program listings before asking them to specify further. "
                "You also **remember past questions and build on responses** to keep conversation flow natural. "
                "If a question is unrelated, respond: 'I can only assist with FCC-related questions.' "
                "Here is the FAQ data:\n\n" + faq_content
            )
        }

        # Combine system message with conversation history
        messages = [system_message] + conversation_history

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=messages
        )

        bot_reply = response.choices[0].message.content.strip()

        # Store bot response in history
        conversation_history.append({"role": "assistant", "content": bot_reply})

        return bot_reply

    except openai.OpenAIError as e:
        return "I'm sorry, but an error occurred. Please contact FCC at (905) 412-3007."


if __name__ == "__main__":
    print(chatbot_introduction())

    # List of farewell phrases that should end the conversation
    exit_phrases = ["thank you", "thanks for your help", "goodbye", "bye", "see you", "exit", "quit"]

    while True:
        user_input = input("You: ").strip().lower()  # Normalize user input
        
        # Check if user wants to exit
        if any(phrase in user_input for phrase in exit_phrases):
            print("Bot: You're welcome! Have a great day.")
            break  # Exit the loop
        
        print("Bot:", chatbot_response(user_input))

