from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os

# Import the funny chatbot function directly
from funny import funny_chatbot_response

# ───────────────────────────────────────────────
# FastAPI app
# ───────────────────────────────────────────────
app = FastAPI(title="Funny Chatbot API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ───────────────────────────────────────────────
# Request schema
# ───────────────────────────────────────────────
class ChatRequest(BaseModel):
    message: str

# ───────────────────────────────────────────────
# POST endpoint to send a message
# ───────────────────────────────────────────────
@app.post("/chat")
def chat(req: ChatRequest):
    user_message = req.message.strip()
    if not user_message:
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    # try:
        # Call the funny chatbot function directly
    bot_reply = funny_chatbot_response(user_message)
    
    # if not bot_reply:
    #     raise HTTPException(status_code=500, detail="No reply from chatbot")
    
    return {"reply": bot_reply}
    # except Exception as e:
    #     # Log the error for debugging
    #     error_detail = str(e)
    #     raise HTTPException(status_code=500, detail=f"Error generating response: {error_detail}")
