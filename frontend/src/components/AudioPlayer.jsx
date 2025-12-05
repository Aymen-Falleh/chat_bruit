import React, { useRef, useState, useEffect } from 'react'
import './AudioPlayer.css'

function AudioPlayer({ audio, onClose }) {
  const audioRef = useRef(null)
  const [isPlaying, setIsPlaying] = useState(false)
  const [currentTime, setCurrentTime] = useState(0)
  const [duration, setDuration] = useState(0)

  useEffect(() => {
    const audioElement = audioRef.current
    if (!audioElement) return

    const updateTime = () => setCurrentTime(audioElement.currentTime)
    const updateDuration = () => setDuration(audioElement.duration)
    const handleEnded = () => setIsPlaying(false)

    audioElement.addEventListener('timeupdate', updateTime)
    audioElement.addEventListener('loadedmetadata', updateDuration)
    audioElement.addEventListener('ended', handleEnded)

    return () => {
      audioElement.removeEventListener('timeupdate', updateTime)
      audioElement.removeEventListener('loadedmetadata', updateDuration)
      audioElement.removeEventListener('ended', handleEnded)
    }
  }, [])

  const togglePlay = () => {
    const audioElement = audioRef.current
    if (!audioElement) return

    if (isPlaying) {
      audioElement.pause()
    } else {
      audioElement.play()
    }
    setIsPlaying(!isPlaying)
  }

  const handleSeek = (e) => {
    const audioElement = audioRef.current
    if (!audioElement) return

    const rect = e.currentTarget.getBoundingClientRect()
    const x = e.clientX - rect.left
    const percent = x / rect.width
    audioElement.currentTime = percent * duration
  }

  const formatTime = (seconds) => {
    if (!seconds || isNaN(seconds)) return '0:00'
    const mins = Math.floor(seconds / 60)
    const secs = Math.floor(seconds % 60)
    return `${mins}:${secs.toString().padStart(2, '0')}`
  }

  return (
    <div className="audio-player-overlay">
      <div className="audio-player">
        <button className="close-button" onClick={onClose}>
          ✕
        </button>
        <div className="audio-content">
          <h3>🎵 Audio Response</h3>
          <p className="audio-text">{audio.text}</p>
          <audio ref={audioRef} src={audio.url} preload="metadata" />
          <div className="audio-controls">
            <button className="play-button" onClick={togglePlay}>
              {isPlaying ? '⏸️' : '▶️'}
            </button>
            <div className="progress-container" onClick={handleSeek}>
              <div 
                className="progress-bar"
                style={{ width: `${duration ? (currentTime / duration) * 100 : 0}%` }}
              />
            </div>
            <div className="time-display">
              <span>{formatTime(currentTime)}</span>
              <span>/</span>
              <span>{formatTime(duration)}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default AudioPlayer

