import { useState } from 'react'
import { Trash2, Tag, ChevronDown, ChevronUp, Check, X, Pencil, Bell, Share2, Play, Pause, FileText } from 'lucide-react'

const CATEGORIES = ['idee', 'aufgabe', 'frage', 'problem', 'konzept', 'notiz']
const WORKFLOW = ['neu', 'in-arbeit', 'bereit', 'geteilt', 'archiviert']
const CAT_COLORS = {
  idee: 'bg-orange-500',
  aufgabe: 'bg-green-600',
  frage: 'bg-blue-500',
  problem: 'bg-red-500',
  konzept: 'bg-purple-500',
  notiz: 'bg-slate-500',
}
const STATUS_COLORS = {
  neu: 'text-slate-400',
  'in-arbeit': 'text-yellow-400',
  bereit: 'text-green-400',
  geteilt: 'text-blue-400',
  archiviert: 'text-slate-500',
}

export default function NoteCard({ note, onDelete, onUpdate }) {
  const [expanded, setExpanded] = useState(false)
  const [editing, setEditing] = useState(false)
  const [editText, setEditText] = useState(note.raw_text)
  const [showDetails, setShowDetails] = useState(false)
  const [tagInput, setTagInput] = useState('')
  const [shareInput, setShareInput] = useState('')
  const [playing, setPlaying] = useState(false)
  const [audioEl, setAudioEl] = useState(null)

  const ts = note.timestamp?.slice(0, 16).replace('T', ' ') || ''
  const isReminder = note.reminder_date && new Date(note.reminder_date) <= new Date()

  const saveEdit = () => {
    onUpdate(note.id, { raw_text: editText })
    setEditing(false)
  }

  const addTag = (e) => {
    if (e.key === 'Enter' && tagInput.trim()) {
      onUpdate(note.id, { tags: [...(note.tags || []), tagInput.trim()] })
      setTagInput('')
    }
  }
  const removeTag = (tag) => onUpdate(note.id, { tags: note.tags.filter(t => t !== tag) })

  const addShare = (e) => {
    if (e.key === 'Enter' && shareInput.trim()) {
      onUpdate(note.id, { share_with: [...(note.share_with || []), shareInput.trim()] })
      setShareInput('')
    }
  }
  const removeShare = (p) => onUpdate(note.id, { share_with: note.share_with.filter(x => x !== p) })

  const playAudio = async () => {
    if (playing && audioEl) {
      audioEl.pause()
      setPlaying(false)
      return
    }
    const a = new Audio(`/api/notes/${note.id}/audio`)
    a.onended = () => setPlaying(false)
    setAudioEl(a)
    setPlaying(true)
    await a.play()
  }

  return (
    <div className={`bg-slate-800 rounded-xl border overflow-hidden transition-colors ${isReminder ? 'border-yellow-500' : 'border-slate-700'}`}>

      {/* Reminder Badge */}
      {isReminder && (
        <div className="bg-yellow-500/10 text-yellow-400 text-xs px-4 py-1 flex items-center gap-1">
          <Bell size={10} /> Erinnerung fällig!
        </div>
      )}

      {/* Main Row */}
      <div className="flex items-start gap-3 p-4">
        <span className={`mt-1 w-2 h-2 rounded-full flex-shrink-0 ${CAT_COLORS[note.category] || 'bg-slate-500'}`} />
        <div className="flex-1 min-w-0">
          <div className="flex items-center gap-2 mb-1">
            <p className="text-xs text-slate-400">{ts}</p>
            <span className={`text-xs font-medium ${STATUS_COLORS[note.workflow_status] || 'text-slate-400'}`}>
              · {note.workflow_status || 'neu'}
            </span>
          </div>
          {editing ? (
            <textarea
              className="w-full bg-slate-700 text-white rounded-lg p-2 text-sm resize-none border border-blue-500 focus:outline-none"
              rows={3}
              value={editText}
              onChange={e => setEditText(e.target.value)}
              autoFocus
            />
          ) : (
            <p className="text-sm text-slate-100 leading-relaxed">
              {expanded ? note.raw_text : note.raw_text.slice(0, 140) + (note.raw_text.length > 140 ? '…' : '')}
            </p>
          )}
        </div>

        {/* Action Buttons */}
        <div className="flex gap-1 flex-shrink-0">
          {editing ? (
            <>
              <button onClick={saveEdit} className="p-1.5 text-green-400 hover:text-green-300"><Check size={14} /></button>
              <button onClick={() => { setEditing(false); setEditText(note.raw_text) }} className="p-1.5 text-slate-400"><X size={14} /></button>
            </>
          ) : (
            <>
              {note.audio_file && (
                <button onClick={playAudio} className={`p-1.5 ${playing ? 'text-green-400' : 'text-slate-400 hover:text-green-400'}`}>
                  {playing ? <Pause size={14} /> : <Play size={14} />}
                </button>
              )}
              <button onClick={() => setEditing(true)} className="p-1.5 text-slate-400 hover:text-blue-400"><Pencil size={14} /></button>
              <button onClick={() => setShowDetails(d => !d)} className="p-1.5 text-slate-400 hover:text-purple-400"><Share2 size={14} /></button>
              <button onClick={() => onDelete(note.id)} className="p-1.5 text-slate-400 hover:text-red-400"><Trash2 size={14} /></button>
              {note.raw_text.length > 140 && (
                <button onClick={() => setExpanded(e => !e)} className="p-1.5 text-slate-400">
                  {expanded ? <ChevronUp size={14} /> : <ChevronDown size={14} />}
                </button>
              )}
            </>
          )}
        </div>
      </div>

      {/* Tags + Category Row */}
      <div className="px-4 pb-3 flex flex-wrap gap-2 items-center border-t border-slate-700/50 pt-2">
        <select
          value={note.category || 'idee'}
          onChange={e => onUpdate(note.id, { category: e.target.value })}
          className="text-xs bg-slate-700 text-slate-300 rounded px-2 py-1 border border-slate-600 focus:outline-none"
        >
          {CATEGORIES.map(c => <option key={c} value={c}>{c}</option>)}
        </select>
        <select
          value={note.workflow_status || 'neu'}
          onChange={e => onUpdate(note.id, { workflow_status: e.target.value })}
          className="text-xs bg-slate-700 text-slate-300 rounded px-2 py-1 border border-slate-600 focus:outline-none"
        >
          {WORKFLOW.map(s => <option key={s} value={s}>{s}</option>)}
        </select>
        {(note.tags || []).map(tag => (
          <span key={tag} className="flex items-center gap-1 bg-slate-700 text-blue-300 text-xs px-2 py-0.5 rounded-full">
            <Tag size={10} />{tag}
            <button onClick={() => removeTag(tag)}><X size={10} className="hover:text-red-400" /></button>
          </span>
        ))}
        <input
          className="bg-transparent text-xs text-slate-300 placeholder-slate-500 border border-dashed border-slate-600 rounded-full px-2 py-0.5 w-20 focus:outline-none focus:border-blue-500"
          placeholder="+ Tag"
          value={tagInput}
          onChange={e => setTagInput(e.target.value)}
          onKeyDown={addTag}
        />
      </div>

      {/* Details Panel: Share + Reminder */}
      {showDetails && (
        <div className="border-t border-slate-700 bg-slate-800/50 p-4 space-y-3">
          {/* Share with */}
          <div>
            <p className="text-xs text-slate-400 mb-1 flex items-center gap-1"><Share2 size={10} /> Teilen mit</p>
            <div className="flex flex-wrap gap-1 mb-1">
              {(note.share_with || []).map(p => (
                <span key={p} className="flex items-center gap-1 bg-slate-700 text-purple-300 text-xs px-2 py-0.5 rounded-full">
                  {p}<button onClick={() => removeShare(p)}><X size={10} /></button>
                </span>
              ))}
            </div>
            <input
              className="w-full bg-slate-700 text-xs text-slate-200 rounded px-2 py-1 border border-slate-600 focus:outline-none focus:border-purple-500 placeholder-slate-500"
              placeholder="Name/E-Mail, Enter zum Hinzufügen"
              value={shareInput}
              onChange={e => setShareInput(e.target.value)}
              onKeyDown={addShare}
            />
          </div>

          {/* Share Date */}
          <div className="flex gap-3">
            <div className="flex-1">
              <p className="text-xs text-slate-400 mb-1 flex items-center gap-1"><Share2 size={10} /> Teilen am</p>
              <input
                type="date"
                value={note.share_date?.slice(0, 10) || ''}
                onChange={e => onUpdate(note.id, { share_date: e.target.value ? e.target.value + 'T00:00:00Z' : null })}
                className="w-full bg-slate-700 text-xs text-slate-200 rounded px-2 py-1 border border-slate-600 focus:outline-none focus:border-purple-500"
              />
            </div>
            <div className="flex-1">
              <p className="text-xs text-slate-400 mb-1 flex items-center gap-1"><Bell size={10} /> Erinnerung</p>
              <input
                type="date"
                value={note.reminder_date?.slice(0, 10) || ''}
                onChange={e => onUpdate(note.id, { reminder_date: e.target.value ? e.target.value + 'T00:00:00Z' : null })}
                className="w-full bg-slate-700 text-xs text-slate-200 rounded px-2 py-1 border border-slate-600 focus:outline-none focus:border-yellow-500"
              />
            </div>
          </div>

          {/* Doc Text (bearbeitbares Dokument) */}
          <div>
            <p className="text-xs text-slate-400 mb-1 flex items-center gap-1"><FileText size={10} /> Dokumentation (bearbeitbar)</p>
            <textarea
              className="w-full bg-slate-700 text-sm text-slate-200 rounded-lg px-3 py-2 border border-slate-600 focus:outline-none focus:border-green-500 resize-none"
              rows={4}
              placeholder="Hier kannst du die Idee ausarbeiten, strukturieren, dokumentieren..."
              value={note.doc_text || ''}
              onChange={e => onUpdate(note.id, { doc_text: e.target.value })}
            />
          </div>
        </div>
      )}
    </div>
  )
}
