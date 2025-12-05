import React from 'react'
import Message from './Message'
import './MessageList.css'

function MessageList({ messages, isLoading }) {
  return (
    <div className="message-list">
      {messages.length === 0 && (
        <div className="welcome-message">
          <p>👋 Hey there! I'm the Funny Chatbot!</p>
          <p>Ask me anything, and I'll respond with humor and wit!</p>
        </div>
      )}
      {messages.map(message => (
        <Message 
          key={message.id} 
          message={message}
        />
      ))}
      {isLoading && (
        <div className="loading-message">
          <div className="typing-indicator">
            <span></span>
            <span></span>
            <span></span>
          </div>
          <p>Bot is thinking...</p>
        </div>
      )}
    </div>
  )
}

export default MessageList

