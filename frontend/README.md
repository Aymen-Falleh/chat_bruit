# Funny Chatbot Frontend

A creative and interactive chatbot frontend with fun features like buttons that move away when you hover over them!

## Features

- 🎨 Beautiful, modern UI with gradient backgrounds
- 😄 Creative interactions (buttons that run away on hover!)
- 💬 Real-time chat interface
- 🔊 Audio playback for bot responses
- 📱 Responsive design
- 🎭 Smooth animations and transitions

## Development

```bash
# Install dependencies
npm install

# Run development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

## Environment Variables

Create a `.env` file in the frontend directory:

```
VITE_API_URL=http://localhost:8000
VITE_AUDIO_API_URL=http://localhost:8001
```

## Docker

The frontend is configured to run in Docker via docker-compose. It will automatically connect to the backend services.

