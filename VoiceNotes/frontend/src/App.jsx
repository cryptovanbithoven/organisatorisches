import { useState, useEffect } from 'react'
import Recorder from './components/Recorder.jsx'
import NotesList from './components/NotesList.jsx'
import ExportPanel from './components/ExportPanel.jsx'
import { Mic, FileJson, RefreshCw } from 'lucide-react'

export default function App() {
  const [notes, setNotes] = useState([])
  const [view, setView] = useState('notes')
  const [loading, setLoading] = useState(false)
  const [toast, setToast] = useState(null)

  const showToast = (msg, type = 'success') => {
    setToast({ msg, type })
    setTimeout(() => setToast(null), 3000)
  }

  const fetchNotes = async () => {
    setLoading(true)
    try {
      const res = await fetch('/api/notes')
      const data = await res.json()
      setNotes(data)
    } catch (e) {
      showToast('Backend nicht erreichbar', 'error')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => { fetchNotes() }, [])

  const handleTranscribed = (note) => {
    setNotes(prev => [note, ...prev])
    showToast('Notiz gespeichert!')
  }

  const handleDelete = async (id) => {
    await fetch(`/api/notes/${id}`, { method: 'DELETE' })
    setNotes(prev => prev.filter(n => n.id !== id))
    showToast('Notiz gelöscht')
  }

  const handleUpdate = async (id, changes) => {
    const res = await fetch(`/api/notes/${id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(changes)
    })
    const updated = await res.json()
    setNotes(prev => prev.map(n => n.id === id ? updated : n))
  }

  return (
    <div className="min-h-screen bg-slate-900 text-slate-100">
      {/* Header */}
      <header className="bg-slate-800 border-b border-slate-700 px-4 py-3 flex items-center justify-between sticky top-0 z-10">
        <div className="flex items-center gap-3">
          <span className="text-2xl">🎙️</span>
          <div>
            <h1 className="text-lg font-bold text-white leading-none">Voice Notes</h1>
            <p className="text-xs text-slate-400">{notes.length} Notizen</p>
          </div>
        </div>
        <div className="flex gap-2">
          <button
            onClick={() => setView('notes')}
            className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${view === 'notes' ? 'bg-blue-600 text-white' : 'bg-slate-700 text-slate-300 hover:bg-slate-600'}`}
          >
            <Mic size={14} className="inline mr-1" />
            Notizen
          </button>
          <button
            onClick={() => setView('export')}
            className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${view === 'export' ? 'bg-purple-600 text-white' : 'bg-slate-700 text-slate-300 hover:bg-slate-600'}`}
          >
            <FileJson size={14} className="inline mr-1" />
            Export
          </button>
          <button onClick={fetchNotes} className="p-1.5 rounded-lg bg-slate-700 text-slate-300 hover:bg-slate-600">
            <RefreshCw size={14} className={loading ? 'animate-spin' : ''} />
          </button>
        </div>
      </header>

      <main className="max-w-2xl mx-auto px-4 py-6 space-y-6">
        {view === 'notes' && (
          <>
            <Recorder onTranscribed={handleTranscribed} onError={(e) => showToast(e, 'error')} />
            <NotesList
              notes={notes}
              onDelete={handleDelete}
              onUpdate={handleUpdate}
            />
          </>
        )}
        {view === 'export' && (
          <ExportPanel notes={notes} onToast={showToast} />
        )}
      </main>

      {/* Toast */}
      {toast && (
        <div className={`fixed bottom-6 left-1/2 -translate-x-1/2 px-4 py-2 rounded-xl text-sm font-medium shadow-xl z-50 transition-all ${
          toast.type === 'error' ? 'bg-red-600 text-white' : 'bg-green-600 text-white'
        }`}>
          {toast.msg}
        </div>
      )}
    </div>
  )
}
