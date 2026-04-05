import { useState } from 'react'
import { Download, Brain, Layers, Code2, FileJson, FileText } from 'lucide-react'

const TASKS = [
  { value: 'zusammenfassen', label: 'Zusammenfassen' },
  { value: 'ausarbeiten', label: 'Ausarbeiten' },
  { value: 'priorisieren', label: 'Priorisieren' },
  { value: 'mindmap', label: 'Mindmap-Gliederung' },
  { value: 'konzept', label: 'Konzept-Dokument' },
]

export default function ExportPanel({ notes, onToast }) {
  const [llmTask, setLlmTask] = useState('zusammenfassen')
  const [windsurfGoal, setWindsurfGoal] = useState('')
  const [mdTitle, setMdTitle] = useState('Meine Ideen')
  const [loading, setLoading] = useState(null)

  const downloadBlob = (content, filename, type = 'application/json') => {
    const blob = new Blob([typeof content === 'string' ? content : JSON.stringify(content, null, 2)], { type })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = filename
    a.click()
    URL.revokeObjectURL(url)
  }

  const exportJson = async () => {
    setLoading('json')
    try {
      const res = await fetch('/api/export/json')
      const data = await res.json()
      downloadBlob(data, 'voice_notes.json')
      onToast('JSON exportiert!')
    } catch { onToast('Export fehlgeschlagen', 'error') }
    finally { setLoading(null) }
  }

  const exportMindmap = async () => {
    setLoading('mindmap')
    try {
      const res = await fetch('/api/export/mindmap')
      const data = await res.json()
      downloadBlob(data, 'voice_notes_mindmap.json')
      onToast('Mindmap exportiert!')
    } catch { onToast('Export fehlgeschlagen', 'error') }
    finally { setLoading(null) }
  }

  const exportLLM = async () => {
    setLoading('llm')
    try {
      const res = await fetch('/api/export/llm-prompt', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ task: llmTask })
      })
      const text = await res.text()
      downloadBlob(text, 'llm_prompt.txt', 'text/plain')
      navigator.clipboard?.writeText(text)
      onToast('LLM Prompt kopiert + gespeichert!')
    } catch { onToast('Export fehlgeschlagen', 'error') }
    finally { setLoading(null) }
  }

  const exportWindsurf = async () => {
    setLoading('windsurf')
    try {
      const res = await fetch('/api/export/windsurf-prompt', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ goal: windsurfGoal })
      })
      const text = await res.text()
      downloadBlob(text, 'windsurf_prompt.txt', 'text/plain')
      navigator.clipboard?.writeText(text)
      onToast('Windsurf Prompt kopiert + gespeichert!')
    } catch { onToast('Export fehlgeschlagen', 'error') }
    finally { setLoading(null) }
  }

  const exportMarkdown = async () => {
    setLoading('markdown')
    try {
      const res = await fetch('/api/export/markdown', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ title: mdTitle })
      })
      const text = await res.text()
      downloadBlob(text, 'ideenarchiv.md', 'text/markdown')
      onToast('Markdown Dokument exportiert!')
    } catch { onToast('Export fehlgeschlagen', 'error') }
    finally { setLoading(null) }
  }

  const count = notes.length

  return (
    <div className="space-y-4">
      <p className="text-sm text-slate-400">{count} Notizen verfügbar für Export</p>

      {/* Raw JSON */}
      <div className="bg-slate-800 rounded-xl border border-slate-700 p-4">
        <div className="flex items-center gap-3 mb-3">
          <FileJson size={20} className="text-slate-300" />
          <div>
            <h3 className="font-semibold text-white text-sm">Raw JSON</h3>
            <p className="text-xs text-slate-400">Alle Notizen als strukturiertes JSON</p>
          </div>
        </div>
        <button
          onClick={exportJson}
          disabled={loading === 'json' || count === 0}
          className="w-full flex items-center justify-center gap-2 bg-slate-600 hover:bg-slate-500 disabled:opacity-50 disabled:cursor-not-allowed text-white text-sm py-2 px-4 rounded-lg transition-colors"
        >
          <Download size={14} />
          {loading === 'json' ? 'Exportiere...' : 'voice_notes.json herunterladen'}
        </button>
      </div>

      {/* Mindmap */}
      <div className="bg-slate-800 rounded-xl border border-slate-700 p-4">
        <div className="flex items-center gap-3 mb-3">
          <Layers size={20} className="text-blue-400" />
          <div>
            <h3 className="font-semibold text-white text-sm">Mindmap JSON</h3>
            <p className="text-xs text-slate-400">Kompatibel mit Mindmap Studio (Gündo)</p>
          </div>
        </div>
        <button
          onClick={exportMindmap}
          disabled={loading === 'mindmap' || count === 0}
          className="w-full flex items-center justify-center gap-2 bg-blue-700 hover:bg-blue-600 disabled:opacity-50 disabled:cursor-not-allowed text-white text-sm py-2 px-4 rounded-lg transition-colors"
        >
          <Download size={14} />
          {loading === 'mindmap' ? 'Exportiere...' : 'Mindmap exportieren'}
        </button>
      </div>

      {/* LLM Prompt */}
      <div className="bg-slate-800 rounded-xl border border-slate-700 p-4">
        <div className="flex items-center gap-3 mb-3">
          <Brain size={20} className="text-orange-400" />
          <div>
            <h3 className="font-semibold text-white text-sm">LLM Prompt</h3>
            <p className="text-xs text-slate-400">Universell für Claude, ChatGPT, Llama etc.</p>
          </div>
        </div>
        <select
          value={llmTask}
          onChange={e => setLlmTask(e.target.value)}
          className="w-full bg-slate-700 text-slate-200 text-sm rounded-lg px-3 py-2 mb-3 border border-slate-600 focus:outline-none focus:border-orange-500"
        >
          {TASKS.map(t => <option key={t.value} value={t.value}>{t.label}</option>)}
        </select>
        <button
          onClick={exportLLM}
          disabled={loading === 'llm' || count === 0}
          className="w-full flex items-center justify-center gap-2 bg-orange-700 hover:bg-orange-600 disabled:opacity-50 disabled:cursor-not-allowed text-white text-sm py-2 px-4 rounded-lg transition-colors"
        >
          <Download size={14} />
          {loading === 'llm' ? 'Generiere...' : 'LLM Prompt exportieren + kopieren'}
        </button>
      </div>

      {/* Windsurf Prompt */}
      <div className="bg-slate-800 rounded-xl border border-purple-800 p-4">
        <div className="flex items-center gap-3 mb-3">
          <Code2 size={20} className="text-purple-400" />
          <div>
            <h3 className="font-semibold text-white text-sm">Windsurf / Cascade Prompt</h3>
            <p className="text-xs text-slate-400">Optimiert für Code-Sessions mit vollem Kontext</p>
          </div>
        </div>
        <input
          type="text"
          value={windsurfGoal}
          onChange={e => setWindsurfGoal(e.target.value)}
          placeholder="Ziel (optional, z.B. 'App bauen für...')"
          className="w-full bg-slate-700 text-slate-200 text-sm rounded-lg px-3 py-2 mb-3 border border-slate-600 focus:outline-none focus:border-purple-500 placeholder-slate-500"
        />
        <button
          onClick={exportWindsurf}
          disabled={loading === 'windsurf' || count === 0}
          className="w-full flex items-center justify-center gap-2 bg-purple-700 hover:bg-purple-600 disabled:opacity-50 disabled:cursor-not-allowed text-white text-sm py-2 px-4 rounded-lg transition-colors"
        >
          <Download size={14} />
          {loading === 'windsurf' ? 'Generiere...' : 'Windsurf Prompt exportieren + kopieren'}
        </button>
      </div>

      {/* Markdown Dokument */}
      <div className="bg-slate-800 rounded-xl border border-green-800 p-4">
        <div className="flex items-center gap-3 mb-3">
          <FileText size={20} className="text-green-400" />
          <div>
            <h3 className="font-semibold text-white text-sm">Markdown Dokument</h3>
            <p className="text-xs text-slate-400">Bearbeitbares Ideenarchiv · nach Kategorie sortiert</p>
          </div>
        </div>
        <input
          type="text"
          value={mdTitle}
          onChange={e => setMdTitle(e.target.value)}
          placeholder="Titel des Dokuments"
          className="w-full bg-slate-700 text-slate-200 text-sm rounded-lg px-3 py-2 mb-3 border border-slate-600 focus:outline-none focus:border-green-500 placeholder-slate-500"
        />
        <button
          onClick={exportMarkdown}
          disabled={loading === 'markdown' || count === 0}
          className="w-full flex items-center justify-center gap-2 bg-green-700 hover:bg-green-600 disabled:opacity-50 disabled:cursor-not-allowed text-white text-sm py-2 px-4 rounded-lg transition-colors"
        >
          <Download size={14} />
          {loading === 'markdown' ? 'Generiere...' : 'Ideenarchiv.md exportieren'}
        </button>
      </div>
    </div>
  )
}
