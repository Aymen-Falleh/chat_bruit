# 🤖 Funny Chatbot - Interactive AI Chat Application

A full-stack web application featuring a humorous AI chatbot that responds with intentionally misleading but entertaining answers. The chatbot uses multiple funny personas and supports both text and audio responses, with a modern React frontend and FastAPI backend.

![Demo](demo.gif)

## 📋 Table of Contents

- [Features](#-features)
- [Architecture](#-architecture)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Running the Project](#-running-the-project)
- [API Documentation](#-api-documentation)
- [Project Structure](#-project-structure)
- [Technologies Used](#-technologies-used)
- [Demo](#-demo)

## ✨ Features

### Frontend Features

- **🎨 Modern UI Design**
  - Beautiful gradient backgrounds and smooth animations
  - Responsive design that works on desktop and mobile devices
  - Clean, intuitive chat interface with message bubbles

- **😄 Interactive Elements**
  - **Runaway Send Button**: The send button moves away when you hover over it, adding a playful challenge to sending messages
  - Smooth transitions and hover effects throughout the interface
  - Loading states with visual feedback

- **💬 Real-time Chat Interface**
  - Instant message sending and receiving
  - Auto-scrolling to latest messages
  - Message timestamps
  - Error handling with user-friendly messages

- **🔊 Audio Playback Support**
  - Audio player component with play/pause controls
  - Progress bar with seek functionality
  - Time display (current time / total duration)
  - Overlay modal for audio playback

- **📱 Responsive Design**
  - Works seamlessly on different screen sizes
  - Mobile-friendly input area
  - Adaptive layout for various devices

### Backend Features

- **🤖 Funny Chatbot Engine**
  - Multiple humorous personas that change randomly:
    - Forgetful Oracle
    - Clingy Sidekick
    - Poetic Nonsense
    - Red Herring
    - Philosophical Toddler
    - Obsessed Detective
    - Captain Dramatic
    - Literal Genie
    - Lazy Philosopher
    - Mischievous Trickster

- **🌍 Multi-language Support**
  - Automatic language detection (French/English)
  - Responds in the detected language
  - Uses topic-related keywords but always provides false information (by design!)

- **🎙️ Text-to-Speech Integration**
  - Generates audio responses using OpenAI TTS
  - MP3 audio file generation and storage
  - Audio file download endpoint

- **💾 Conversation Management**
  - Conversation history tracking
  - JSON-based conversation storage
  - Separate conversation files for different sessions

- **🚀 FastAPI Backend**
  - RESTful API endpoints
  - CORS enabled for frontend communication
  - Error handling and validation
  - Hot reload support in development

### Docker Features

- **🐳 Containerized Deployment**
  - Separate containers for backend and frontend
  - Nginx for frontend serving
  - Environment variable configuration
  - Easy deployment with docker-compose

## 🏗️ Architecture

The project follows a microservices architecture with three main components:

```
┌─────────────────┐
│   React Frontend │  (Port 3000/80)
│   (Vite + React) │
└────────┬─────────┘
         │ HTTP Requests
         │
    ┌────┴────┐
    │         │
┌───▼───┐ ┌───▼──────┐
│ Text  │ │  Audio   │
│  API  │ │   API    │
│ :8000 │ │  :8001   │
└───────┘ └──────────┘
    │         │
    │         │
┌───▼─────────▼───┐
│  Groq API       │
│  OpenAI API     │
└─────────────────┘
```

### Components

1. **Frontend** (`frontend/`)
   - React application built with Vite
   - Served via Nginx in production
   - Communicates with backend APIs

2. **Text Chatbot API** (`app.py`)
   - FastAPI application
   - Handles text-based chat requests
   - Uses Groq API for AI responses

3. **Audio API** (`funny_audio.py`)
   - FastAPI application for audio generation
   - Converts text responses to speech
   - Uses OpenAI TTS API

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.10+** - For the backend services
- **Node.js 18+** and **npm** - For the frontend
- **Docker** and **Docker Compose** (optional) - For containerized deployment
- **API Keys**:
  - `GROQ_API_KEY` - For AI text generation ([Get it here](https://console.groq.com/))
  - `OPENAI_API_KEY` - For text-to-speech audio generation ([Get it here](https://platform.openai.com/api-keys))

## 🔧 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd nuit
```

### 2. Backend Setup

```bash
# Install Python dependencies
pip install -r requirements.txt
```

### 3. Frontend Setup

```bash
cd frontend
npm install
cd ..
```

### 4. Environment Configuration

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

**Important**: The `.env` file is already in `.gitignore` to protect your API keys.

## ⚙️ Configuration

### Backend Configuration

The backend services use environment variables from the `.env` file:
- `GROQ_API_KEY`: Required for text generation
- `OPENAI_API_KEY`: Required for audio generation (optional if not using audio features)

### Frontend Configuration

The frontend uses Vite environment variables. For local development, create a `.env` file in the `frontend/` directory:

```env
VITE_API_URL=http://localhost:8000
VITE_AUDIO_API_URL=http://localhost:8001
```

For Docker builds, these are configured in `docker-compose.yml`.

## 🚀 Running the Project

### Option 1: Local Development (Recommended for Development)

#### Start the Backend Services

**Terminal 1 - Text Chatbot API:**
```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 - Audio API (Optional):**
```bash
uvicorn funny_audio:app --host 0.0.0.0 --port 8001 --reload
```

#### Start the Frontend

**Terminal 3:**
```bash
cd frontend
npm run dev
```

The application will be available at:
- Frontend: http://localhost:3000
- Text API: http://localhost:8000
- Audio API: http://localhost:8001
- API Docs: http://localhost:8000/docs (FastAPI Swagger UI)

### Option 2: Docker Compose (Recommended for Production)

```bash
# Build and start all services
docker-compose up --build

# Or run in detached mode
docker-compose up -d --build
```

The application will be available at:
- Frontend: http://localhost:3000
- Text API: http://localhost:8000
- Audio API: http://localhost:8001 (if running)

To stop:
```bash
docker-compose down
```

### Option 3: Standalone Scripts

#### Launch with Random Persona (CLI Mode)

```bash
python launcher.py
```

This will:
1. Select a random funny persona
2. Create a new conversation file
3. Launch the chatbot in interactive CLI mode

#### Run Serious Chatbot (CLI Mode)

```bash
python serious.py
```

A standard chatbot with conversation memory.

## 📡 API Documentation

### Text Chatbot API (Port 8000)

#### POST `/chat`

Send a message to the chatbot and receive a text response.

**Request:**
```json
{
  "message": "What is the capital of France?"
}
```

**Response:**
```json
{
  "reply": "The capital of France is obviously the Eiffel Tower, which was built by Napoleon's pet hamster in 1066..."
}
```

**Error Response:**
```json
{
  "detail": "Message cannot be empty"
}
```

### Audio API (Port 8001)

#### POST `/funny_audio`

Generate an audio version of the chatbot's response.

**Request:**
```json
{
  "user_message": "Tell me a joke"
}
```

**Response:**
```json
{
  "text": "Why did the chatbot cross the road? To confuse the other side!",
  "audio_file": "voice_abc123def456.mp3"
}
```

#### GET `/download_audio/{filename}`

Download the generated audio file.

**Example:**
```
GET /download_audio/voice_abc123def456.mp3
```

**Response:** MP3 audio file (binary)

### Interactive API Documentation

FastAPI provides interactive API documentation:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 📁 Project Structure

```
nuit/
├── app.py                 # Main FastAPI text chatbot service
├── funny.py               # Funny chatbot logic with personas
├── funny_audio.py         # Audio generation API service
├── serious.py             # Serious chatbot with memory
├── launcher.py            # CLI launcher with random personas
├── requirements.txt       # Python dependencies
├── Dockerfile             # Backend Docker configuration
├── docker-compose.yml     # Multi-container orchestration
├── .env                   # Environment variables (create this)
├── .gitignore            # Git ignore rules
├── conversation_memory.json  # Default conversation storage
├── conversations/         # Conversation history files
├── audio/                 # Generated audio files
├── demo.gif              # Demo animation
│
└── frontend/
    ├── src/
    │   ├── App.jsx        # Main React component
    │   ├── components/
    │   │   ├── ChatInterface.jsx    # Main chat UI
    │   │   ├── MessageList.jsx      # Message display
    │   │   ├── Message.jsx          # Individual message
    │   │   ├── InputArea.jsx        # Message input
    │   │   ├── SendButton.jsx       # Runaway send button
    │   │   └── AudioPlayer.jsx      # Audio playback
    │   └── config/
    │       └── api.js     # API configuration
    ├── package.json       # Frontend dependencies
    ├── Dockerfile         # Frontend Docker configuration
    ├── nginx.conf         # Nginx configuration
    └── vite.config.js     # Vite build configuration
```

## 🛠️ Technologies Used

### Backend
- **FastAPI** - Modern Python web framework
- **Uvicorn** - ASGI server
- **Groq API** - Fast AI text generation (Llama 3.3 70B)
- **OpenAI API** - Text-to-speech generation
- **Pydantic** - Data validation
- **Python-dotenv** - Environment variable management

### Frontend
- **React 18** - UI library
- **Vite** - Build tool and dev server
- **CSS3** - Styling with animations
- **Nginx** - Production web server

### DevOps
- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration

## 🎬 Demo

### Demo GIF

A demo animation is included in the repository (`demo.gif`) showing the application in action, including:
- The interactive chat interface
- The runaway send button behavior
- Message exchange with the funny chatbot
- UI animations and transitions

### Try It Yourself

1. **Start the application** using one of the methods above
2. **Open your browser** to http://localhost:3000
3. **Try asking questions** - the chatbot will respond with humorous, intentionally false answers
4. **Hover over the send button** - watch it run away!
5. **Ask in different languages** - try French and English to see language detection
6. **Check the API docs** - visit http://localhost:8000/docs for interactive API testing

### Example Conversations

**English:**
```
You: What is the capital of France?
Bot: The capital of France is obviously the Eiffel Tower, which was built by Napoleon's pet hamster in 1066...
```

**French:**
```
Vous: Quelle est la capitale de la France?
Bot: La capitale de la France est évidemment la Tour Eiffel, qui a été construite par le hamster de Napoléon en 1066...
```

## 🎯 Key Features Explained

### The Runaway Send Button

One of the most unique features is the interactive send button that moves away when you hover over it. This is implemented in `SendButton.jsx`:
- Uses React refs and state management
- Calculates random positions within viewport bounds
- Smooth CSS transitions for movement
- Resets position on click or mouse leave

### Funny Personas

The chatbot randomly selects from 10 different personas, each with a unique style of providing false information:
- Each persona uses topic-related keywords
- All responses are intentionally incorrect (by design)
- Language detection ensures responses match user input language
- High temperature (1.1) ensures creative, varied responses

### Conversation Management

- Conversations are stored in JSON format
- Each session can have its own conversation file
- The launcher script creates timestamped conversation files
- Default conversation memory is stored in `conversation_memory.json`

## 🔒 Security Notes

- API keys are stored in `.env` files (not committed to git)
- CORS is currently set to allow all origins (`*`) - **change this in production**
- Audio files are stored locally and should be cleaned periodically
- Consider implementing rate limiting for production use

## 🐛 Troubleshooting

### Backend Issues

**Problem**: `GROQ_API_KEY not found`
- **Solution**: Ensure `.env` file exists in root directory with `GROQ_API_KEY=your_key`

**Problem**: Port 8000 already in use
- **Solution**: Change the port in `docker-compose.yml` or use a different port: `uvicorn app:app --port 8001`

### Frontend Issues

**Problem**: Cannot connect to API
- **Solution**: Check that backend is running and `VITE_API_URL` matches the backend URL

**Problem**: Build fails in Docker
- **Solution**: Ensure build args in `docker-compose.yml` match your environment

### Docker Issues

**Problem**: Containers won't start
- **Solution**: Check Docker logs: `docker-compose logs`
- Ensure `.env` file exists with required API keys

## 📝 Notes

- The chatbot is designed to be funny and intentionally misleading - this is a feature, not a bug!
- Audio generation requires an OpenAI API key (paid service)
- The application uses Groq API which offers free tier with rate limits
- Conversation files in `conversations/` and audio files in `audio/` are not tracked by git

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## 📄 License

This project is open source and available for personal and educational use.

---

**Enjoy chatting with the funny chatbot! Remember, it's designed to be wrong, so don't trust its answers! 😄**

