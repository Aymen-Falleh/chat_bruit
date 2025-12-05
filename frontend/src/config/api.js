// API Configuration
export const API_CONFIG = {
  BASE_URL: import.meta.env.VITE_API_URL || 'http://localhost:8000',
}

// API Endpoints
export const API_ENDPOINTS = {
  CHAT: `${API_CONFIG.BASE_URL}/chat`,
}

// API Helper Functions
export const api = {
  async chat(message) {
    const response = await fetch(API_ENDPOINTS.CHAT, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ message }),
    })

    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: 'Failed to get response' }))
      throw new Error(error.detail || 'Failed to get response')
    }

    return await response.json()
  },
}

