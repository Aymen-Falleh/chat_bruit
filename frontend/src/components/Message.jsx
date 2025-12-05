import React from 'react'
import './Message.css'

function Message({ message }) {
  const isUser = message.sender === 'user'
  
  return (
    <div className={`message ${isUser ? 'message-user' : 'message-bot'}`}>
      <div className="message-content">
        <div className="message-header">
          <span className="message-sender">
            {isUser ? '👤 You' : '🤖 Bot'}
          </span>
          <span className="message-time">
            {new Date(message.timestamp).toLocaleTimeString([], { 
              hour: '2-digit', 
              minute: '2-digit' 
            })}
          </span>
        </div>
        <div className={`message-text ${message.isError ? 'message-error' : ''}`}>
          {message.text}
        </div>
      </div>
    </div>
  )
}

export default Message

