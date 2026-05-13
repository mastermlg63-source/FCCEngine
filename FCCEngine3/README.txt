# FCCEngine3 Chatbot

## Setup Instructions

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up your OpenAI API key:
   - Open `.env` file and replace `your-api-key-here` with your actual OpenAI API key.

3. Run the chatbot server:
   ```bash
   python chatbot.py
   ```

4. Available API Endpoints:
   - `POST /chat` → Send user message (`{"user_id": "123", "message": "Hello"}`)
   - `GET /faqs` → Get FAQ data
   - `POST /reset` → Reset session memory (`{"user_id": "123"}`)
