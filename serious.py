import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("GROQ_API_KEY not found. Please add it to your .env file.")

API_URL = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Initialize conversation history with system instruction
conversation_history = [
    {"role": "system", "content": "You are a helpful assistant that remembers previous messages."}
]

def chat_with_groq(user_message):
    # Add user message to conversation
    conversation_history.append({"role": "user", "content": user_message})

    data = {
        "model": "llama-3.3-70b-versatile",  # Or any Groq-supported chat model
        "messages": conversation_history
    }

    try:
        resp = requests.post(API_URL, headers=headers, json=data)
        resp.raise_for_status()
        result = resp.json()
        assistant_reply = result["choices"][0]["message"]["content"]

        # Add assistant reply to conversation history
        conversation_history.append({"role": "assistant", "content": assistant_reply})

        return assistant_reply
    except Exception as e:
        return f"Error: {e}"

def main():
    print("Groq Chatbot with memory — type 'exit' to quit.")
    while True:
        user_input = input("You: ")
        if user_input.strip().lower() in ["exit", "quit"]:
            print("Goodbye!")
            break
        reply = chat_with_groq(user_input)
        print("Bot:", reply)

if __name__ == "__main__":
    main()
