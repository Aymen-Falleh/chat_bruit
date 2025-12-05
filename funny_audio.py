import os
import uuid
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv
from openai import OpenAI

# Load API key
load_dotenv()

# Import your funny chatbot generator
from funny import funny_chatbot_response

app = FastAPI()

# Initialize OpenAI client lazily
_client = None

def get_openai_client():
    """Get or create OpenAI client instance"""
    global _client
    if _client is None:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable is not set")
        _client = OpenAI(api_key=api_key)
    return _client

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatInput(BaseModel):
    user_message: str


@app.post("/funny_audio")
async def funny_audio(input: ChatInput):
    try:
        # 1. Get chatbot funny response
        chatbot_text = funny_chatbot_response(input.user_message)

        # 2. Generate random MP3 filename
        audio_dir = "audio"
        os.makedirs(audio_dir, exist_ok=True)
        output_filename = f"voice_{uuid.uuid4().hex}.mp3"
        output_path = os.path.join(audio_dir, output_filename)

        # 3. Get OpenAI client and generate TTS audio
        client = get_openai_client()
        response = client.audio.speech.create(
            model="tts-1",
            voice="alloy",
            input=chatbot_text
        )

        # Save audio file
        with open(output_path, "wb") as f:
            f.write(response.content)

        # Return text + file name
        return {
            "text": chatbot_text,
            "audio_file": output_filename
        }
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating audio: {str(e)}")


@app.get("/download_audio/{filename}")
async def download_audio(filename: str):
    audio_dir = "audio"
    file_path = os.path.join(audio_dir, filename)
    if not os.path.exists(file_path):
        # Fallback to root directory for backward compatibility
        file_path = filename
    return FileResponse(
        file_path,
        media_type="audio/mpeg",
        filename=filename
    )
