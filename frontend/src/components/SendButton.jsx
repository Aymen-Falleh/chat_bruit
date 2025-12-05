import React, { useState, useRef } from 'react'
import './SendButton.css'

function SendButton({ onClick, disabled }) {
  const [position, setPosition] = useState({ x: 0, y: 0 })
  const [isHovered, setIsHovered] = useState(false)
  const buttonRef = useRef(null)

  const handleMouseEnter = (e) => {
    if (disabled) return
    
    setIsHovered(true)
    const button = buttonRef.current
    if (!button) return

    const rect = button.getBoundingClientRect()
    const maxX = window.innerWidth - rect.width - 20
    const maxY = window.innerHeight - rect.height - 20
    
    // Random position that keeps button on screen
    const newX = Math.random() * maxX
    const newY = Math.random() * maxY
    
    setPosition({ x: newX, y: newY })
    
    // Move button to random position
    button.style.position = 'fixed'
    button.style.left = `${newX}px`
    button.style.top = `${newY}px`
    button.style.transition = 'all 0.3s ease'
  }

  const handleMouseLeave = () => {
    setIsHovered(false)
    const button = buttonRef.current
    if (!button) return
    
    // Reset position after a delay
    setTimeout(() => {
      if (button) {
        button.style.position = ''
        button.style.left = ''
        button.style.top = ''
      }
    }, 300)
  }

  const handleClick = (e) => {
    if (disabled) return
    // Reset position immediately on click
    const button = buttonRef.current
    if (button) {
      button.style.position = ''
      button.style.left = ''
      button.style.top = ''
    }
    onClick(e)
  }

  return (
    <button
      ref={buttonRef}
      className={`send-button ${disabled ? 'disabled' : ''} ${isHovered ? 'running-away' : ''}`}
      onClick={handleClick}
      onMouseEnter={handleMouseEnter}
      onMouseLeave={handleMouseLeave}
      disabled={disabled}
      type="submit"
    >
      {disabled ? '⏳' : '🚀'}
      <span className="button-text">Send</span>
    </button>
  )
}

export default SendButton

