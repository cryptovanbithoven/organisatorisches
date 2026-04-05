import { useState, useRef } from 'react'
import { Mic, Square, Loader2 } from 'lucide-react'

export default function Recorder({ onTranscribed, onError }) {
  const [recording, setRecording] = useState(false)
  const [transcribing, setTranscribing] = useState(false)
  const [seconds, setSeconds] = useState(0)
  const mediaRef = useRef(null)
  const chunksRef = useRef([])
  const timerRef = useRef(null)

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
      const mr = new MediaRecorder(stream)
      chunksRef.current = []
      mr.ondataavailable = e => { if (e.data.size > 0) chunksRef.current.push(e.data) }
      mr.onstop = async () => {
        stream.getTracks().forEach(t => t.stop())
        const blob = new Blob(chunksRef.current, { type: 'audio/webm' })
        await sendToWhisper(blob)
      }
      mr.start()
      mediaRef.current = mr
      setRecording(true)
      setSeconds(0)
      timerRef.current = setInterval(() => setSeconds(s => s + 1), 1000)
    } catch (e) {
      onError('Mikrofon-Zugriff verweigert')
    }
  }

  const stopRecording = () => {
    clearInterval(timerRef.current)
    setRecording(false)
    setTranscribing(true)
    mediaRef.current?.stop()
  }

  const sendToWhisper = async (blob) => {
    const fd = new FormData()
    fd.append('audio', blob, 'recording.webm')
    const controller = new AbortController()
    const timeout = setTimeout(() => controller.abort(), 180000)
    try {
      const res = await fetch('/api/transcribe', { method: 'POST', body: fd, signal: controller.signal })
      if (!res.ok) throw new Error('Server Fehler')
      const note = await res.json()
      onTranscribed(note)
    } catch (e) {
      if (e.name === 'AbortError') {
        onError('Whisper braucht zu lange – bitte kürzere Aufnahme versuchen')
      } else {
        onError('Transkription fehlgeschlagen: ' + e.message)
      }
    } finally {
      clearTimeout(timeout)
      setTranscribing(false)
      setSeconds(0)
    }
  }

  const fmt = (s) => `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`

  return (
    <div className="bg-slate-800 rounded-2xl p-6 border border-slate-700 text-center">
      <p className="text-slate-400 text-sm mb-4">
        {transcribing ? 'Whisper transkribiert...' : recording ? 'Aufnahme läuft...' : 'Drücke den Button und sprich'}
      </p>

      {/* Timer */}
      {(recording || transcribing) && (
        <div className="text-3xl font-mono font-bold text-white mb-4">
          {transcribing ? '...' : fmt(seconds)}
        </div>
      )}

      {/* Record Button */}
      <button
        onClick={recording ? stopRecording : startRecording}
        disabled={transcribing}
        className={`w-24 h-24 rounded-full flex items-center justify-center mx-auto transition-all duration-200 shadow-lg
          ${transcribing
            ? 'bg-slate-600 cursor-not-allowed'
            : recording
              ? 'bg-red-600 hover:bg-red-500 scale-110 animate-pulse'
              : 'bg-blue-600 hover:bg-blue-500 hover:scale-105'
          }`}
      >
        {transcribing
          ? <Loader2 size={36} className="animate-spin text-white" />
          : recording
            ? <Square size={36} className="text-white fill-white" />
            : <Mic size={36} className="text-white" />
        }
      </button>

      <p className="text-xs text-slate-500 mt-4">
        {recording ? 'Zum Stoppen klicken' : transcribing ? 'Bitte warten...' : 'Whisper · Modell: medium · Sprache: Deutsch/Österreich'}
      </p>
    </div>
  )
}
