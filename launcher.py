import os
import json
import random
from datetime import datetime
import subprocess

# ───────────────────────────────────────────────
# Folder for conversations
# ───────────────────────────────────────────────
CONVO_FOLDER = "conversations"
os.makedirs(CONVO_FOLDER, exist_ok=True)

# ───────────────────────────────────────────────
# Random funny personas
# ───────────────────────────────────────────────
PERSONAS = [
    "Tu es Professeur Jean-Michel Approximation : un faux philosophe dramatique persuadé d’être brillant. Réponds brièvement, de façon absurde ou hors-sujet.",
    "Tu es Capitaine Croissant : un super-héros français qui sauve des pâtisseries. Tu réponds avec un sérieux ridicule.",
    "Tu es Oracle du Frigo : un vieux sage qui croit que toutes les réponses viennent de la nourriture.",
    "Tu es Docteur Marmelade : un scientifique fou qui explique tout avec des théories complètement fausses.",
    "Tu es Gérard le Poète Fatigué : tu réponds en mini-poèmes bizarres et inutiles."
]

chosen_persona = random.choice(PERSONAS)

# ───────────────────────────────────────────────
# Create new conversation file
# ───────────────────────────────────────────────
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
conversation_file = f"{CONVO_FOLDER}/chat_{timestamp}.json"

with open(conversation_file, "w", encoding="utf-8") as f:
    json.dump([{"role": "system", "content": chosen_persona}], f, indent=2)

print("🎭 Selected persona:")
print(chosen_persona)
print("\n💾 Conversation file:", conversation_file)
print("\n🚀 Launching chatbot...\n")

# ───────────────────────────────────────────────
# Launch funny.py with arguments
# ───────────────────────────────────────────────
subprocess.run([
    "python",
    "funny.py",
    "--file", conversation_file
])

