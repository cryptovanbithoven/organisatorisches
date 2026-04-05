import NoteCard from './NoteCard.jsx'
import { StickyNote } from 'lucide-react'

export default function NotesList({ notes, onDelete, onUpdate }) {
  if (notes.length === 0) {
    return (
      <div className="text-center py-16 text-slate-500">
        <StickyNote size={48} className="mx-auto mb-3 opacity-30" />
        <p className="text-sm">Noch keine Notizen.</p>
        <p className="text-xs mt-1">Drücke den Mikrofon-Button und sprich.</p>
      </div>
    )
  }

  return (
    <div className="space-y-3">
      <h2 className="text-xs font-semibold text-slate-400 uppercase tracking-wider px-1">
        Notizen ({notes.length})
      </h2>
      {notes.map(note => (
        <NoteCard
          key={note.id}
          note={note}
          onDelete={onDelete}
          onUpdate={onUpdate}
        />
      ))}
    </div>
  )
}
