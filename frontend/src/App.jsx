import React, { useState, useRef, useEffect } from 'react'
import ChatInterface from './components/ChatInterface'
import './App.css'

function App() {
  return (
    <div className="app">
      <div className="app-header">
        <h1 className="title">🤖 Funny Chatbot 🤖</h1>
        <p className="subtitle">Try to catch me if you can! 😏</p>
      </div>
      <ChatInterface />
    </div>
  )
}

export default App

