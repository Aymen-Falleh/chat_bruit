# Frontend-Backend API Connection

## Backend Routes

### Text Chatbot API (Port 8000)
- **Endpoint**: `POST /chat`
- **Request Body**: `{ "message": "user message here" }`
- **Response**: `{ "reply": "bot response here" }`

### Audio API (Port 8001)
- **Endpoint**: `POST /funny_audio`
- **Request Body**: `{ "user_message": "user message here" }`
- **Response**: `{ "text": "bot response", "audio_file": "voice_xxx.mp3" }`

- **Endpoint**: `GET /download_audio/{filename}`
- **Response**: MP3 audio file

## Frontend Configuration

### API Configuration File
Located at: `frontend/src/config/api.js`

This file centralizes all API endpoints and provides helper functions:
- `api.chat(message)` - Sends a message to the chatbot
- `api.generateAudio(userMessage)` - Generates audio for a message

### Environment Variables
The frontend uses Vite environment variables that are injected at build time:
- `VITE_API_URL` - Base URL for text chatbot (default: http://localhost:8000)
- `VITE_AUDIO_API_URL` - Base URL for audio API (default: http://localhost:8001)

### Docker Configuration
The Docker build process injects these URLs via build arguments in `docker-compose.yml`:
```yaml
build:
  context: ./frontend
  args:
    - VITE_API_URL=http://localhost:8000
    - VITE_AUDIO_API_URL=http://localhost:8001
```

## Connection Flow

1. **User sends message** → `ChatInterface.handleSendMessage()`
2. **Calls** → `api.chat(message)`
3. **Makes request** → `POST http://localhost:8000/chat`
4. **Backend processes** → Returns `{ "reply": "..." }`
5. **Frontend displays** → Bot message in chat

### Audio Flow

1. **User clicks "Play Audio"** → `ChatInterface.handlePlayAudio()`
2. **Calls** → `api.generateAudio(messageText)`
3. **Makes request** → `POST http://localhost:8001/funny_audio`
4. **Backend generates** → Returns `{ "text": "...", "audio_file": "..." }`
5. **Frontend downloads** → `GET http://localhost:8001/download_audio/{filename}`
6. **Plays audio** → AudioPlayer component

## CORS Configuration

Both backend services have CORS enabled to allow frontend requests:
- `app.py` - Text chatbot API
- `funny_audio.py` - Audio API

Both allow all origins (`allow_origins=["*"]`) for development.

