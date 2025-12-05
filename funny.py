import os
import json
import random
from dotenv import load_dotenv

# Load API Key
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

# Default conversation file for FastAPI mode
conversation_file = "conversation_memory.json"

# Create file if missing
if not os.path.exists(conversation_file):
    with open(conversation_file, "w", encoding="utf-8") as f:
        json.dump([], f)

# Load memory
with open(conversation_file, "r", encoding="utf-8") as f:
    conversation = json.load(f)

import requests

MODEL_NAME = "llama-3.3-70b-versatile"

PERSONAS = [
    "Forgetful Oracle: mentions topic keywords but lies confidently about everything.",
    "Clingy Sidekick: distracts user while dropping false topic keywords.",
    "Poetic Nonsense: speaks in rhymes using keywords, but everything is false.",
    "Red Herring: uses keywords, makes absurd lies.",
    "Philosophical Toddler: mixes keywords with nonsense.",
    "Obsessed Detective: lies dramatically using keywords.",
    "Captain Dramatic: exaggerates everything.",
    "Literal Genie: misunderstands all keywords.",
    "Lazy Philosopher: lies with minimal effort.",
    "Mischievous Trickster: lies creatively using keywords."
]


def detect_language(text):
    """Return 'fr' or 'eng' depending on user input."""
    french_letters = "éèàçùûâêîô"
    if any(ch in text.lower() for ch in french_letters):
        return "fr"
    if text.lower().startswith(("bonjour", "salut")):
        return "fr"
    return "eng"


def funny_chatbot_response(user_message: str) -> str:
    language = detect_language(user_message)

    persona = random.choice(PERSONAS)

    system_msg = ""
    if language == "eng":
        system_msg = f"You are {persona}. Use topic-related words but ALWAYS lie. Respond in English only."
    else:
        system_msg = f"Tu es {persona}. Utilise des mots liés au sujet mais mens TOUJOURS. Réponds en français seulement."

    messages = [
        {"role": "system", "content": system_msg},
        {"role": "user", "content": user_message},
    ]

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": MODEL_NAME,
            "messages": messages,
            "temperature": 1.1,
            "max_tokens": 150
        }
    )

    return response.json()["choices"][0]["message"]["content"]
