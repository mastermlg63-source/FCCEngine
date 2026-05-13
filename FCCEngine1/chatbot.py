import json
import openai
import os
from rapidfuzz import process

# Load FAQs from JSON file
def load_faqs():
    with open("faqs.json", "r", encoding="utf-8") as file:
        return json.load(file)

faqs = load_faqs()

# OpenAI API Key (Replace with your actual API key)
openai.api_key = None

def chatbot_introduction():
    return ("Hello, I am FCCEngine1, a chatbot designed to assist you in any queries you may have. "
            "If you may, please state your name and your issue, and I will help you out!")

def find_best_faq_match(user_input):
    """Find the closest FAQ match using fuzzy search with error handling."""
    questions = list(faqs.keys())
    
    # Try to find a best match
    best_match = process.extractOne(user_input, questions, score_cutoff=50)  # Lowered to 50% similarity

    # Ensure we have a valid match before returning an answer
    if best_match:
        return faqs.get(best_match[0])  # Return FAQ answer if match is found
    return None  # No match found


def chatbot_response(user_input):
    """Generate a response based on user input with improved FAQ matching and topic restriction."""
    
    # Step 1: Try to answer using FAQ
    faq_answer = find_best_faq_match(user_input)
    if faq_answer:
        return faq_answer  # If FAQ answer is found, return it

    # Step 2: Ensure the question is relevant to FCC
    fcc_keywords = ["FCC", "Futures Canadian College", "course", "tuition", "admissions", "certificate", "diploma", "student", "campus", "contact"]
    if not any(keyword.lower() in user_input.lower() for keyword in fcc_keywords):
        return "I'm sorry, but I am a chatbot designed to assist with FCC-related questions only. Please ask about our programs, tuition, or admissions."

    # Step 3: If it's relevant, ask GPT-4o
    client = openai.OpenAI(api_key=openai.api_key)

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are an FCC customer service bot. Answer questions only about FCC courses, costs, and admissions."},
                {"role": "user", "content": user_input}
            ]
        )
        return response.choices[0].message.content

    except Exception as e:
        return "I'm sorry, but I'm unable to retrieve the information at the moment. Please contact our onsite operator at (905) 412-3007 or email info@futurescollege.ca for further assistance."


if __name__ == "__main__":
    print(chatbot_introduction())
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break
        print("Bot:", chatbot_response(user_input))