import React, { useState, useRef } from 'react'
import SendButton from './SendButton'
import './InputArea.css'

function InputArea({ onSendMessage, isLoading }) {
  const [input, setInput] = useState('')
  const inputRef = useRef(null)

  const handleSubmit = (e) => {
    e.preventDefault()
    if (input.trim() && !isLoading) {
      onSendMessage(input)
      setInput('')
      inputRef.current?.focus()
    }
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSubmit(e)
    }
  }

  return (
    <form className="input-area" onSubmit={handleSubmit}>
      <div className="input-wrapper">
        <textarea
          ref={inputRef}
          className="message-input"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Type your message here... (Press Enter to send)"
          rows="1"
          disabled={isLoading}
        />
        <SendButton 
          onClick={handleSubmit} 
          disabled={!input.trim() || isLoading}
        />
      </div>
    </form>
  )
}

export default InputArea

