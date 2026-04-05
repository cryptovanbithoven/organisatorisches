import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, PlainTextResponse, FileResponse
from pydantic import BaseModel

from whisper_helper import transcribe_audio
from export_helper import export_mindmap, export_llm_prompt, export_windsurf_prompt, export_markdown

app = FastAPI(title="VoiceNotes API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

NOTES_FILE = Path("/app/data/notes.json")
AUDIO_DIR = Path("/app/data/audio")
WHISPER_MODEL = "medium"


def load_notes() -> List[dict]:
    if not NOTES_FILE.exists():
        NOTES_FILE.parent.mkdir(parents=True, exist_ok=True)
        NOTES_FILE.write_text("[]")
    return json.loads(NOTES_FILE.read_text())


def save_notes(notes: List[dict]):
    NOTES_FILE.write_text(json.dumps(notes, ensure_ascii=False, indent=2))


def make_note(overrides: dict = {}) -> dict:
    return {
        "id": str(uuid.uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "raw_text": "",
        "tags": [],
        "category": "idee",
        "workflow_status": "neu",
        "share_with": [],
        "share_date": None,
        "reminder_date": None,
        "audio_file": None,
        "doc_text": None,
        **overrides
    }


class NoteUpdate(BaseModel):
    raw_text: Optional[str] = None
    tags: Optional[List[str]] = None
    category: Optional[str] = None
    workflow_status: Optional[str] = None
    share_with: Optional[List[str]] = None
    share_date: Optional[str] = None
    reminder_date: Optional[str] = None
    doc_text: Optional[str] = None


class LLMExportRequest(BaseModel):
    note_ids: Optional[List[str]] = None
    task: str = "zusammenfassen"


class WindsurfExportRequest(BaseModel):
    note_ids: Optional[List[str]] = None
    goal: str = ""


class MarkdownExportRequest(BaseModel):
    note_ids: Optional[List[str]] = None
    title: str = "Meine Ideen"


@app.get("/api/health")
def health():
    notes = load_notes()
    due = [n for n in notes if n.get("reminder_date") and n["reminder_date"] <= datetime.now(timezone.utc).isoformat()]
    return {"status": "ok", "whisper_model": WHISPER_MODEL, "notes_count": len(notes), "reminders_due": len(due)}


@app.post("/api/transcribe")
async def transcribe(audio: UploadFile = File(...)):
    audio_bytes = await audio.read()
    try:
        text = transcribe_audio(audio_bytes, WHISPER_MODEL)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Whisper Fehler: {str(e)}")

    note_id = str(uuid.uuid4())

    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    audio_path = AUDIO_DIR / f"{note_id}.webm"
    audio_path.write_bytes(audio_bytes)

    note = make_note({
        "id": note_id,
        "raw_text": text,
        "audio_file": f"{note_id}.webm"
    })
    notes = load_notes()
    notes.insert(0, note)
    save_notes(notes)
    return note


@app.get("/api/notes")
def get_notes():
    return load_notes()


@app.get("/api/notes/reminders")
def get_reminders():
    now = datetime.now(timezone.utc).isoformat()
    notes = load_notes()
    return [n for n in notes if n.get("reminder_date") and n["reminder_date"] <= now]


@app.post("/api/notes")
def create_note(body: dict):
    note = make_note({
        "raw_text": body.get("raw_text", ""),
        "tags": body.get("tags", []),
        "category": body.get("category", "idee"),
    })
    notes = load_notes()
    notes.insert(0, note)
    save_notes(notes)
    return note


@app.put("/api/notes/{note_id}")
def update_note(note_id: str, body: NoteUpdate):
    notes = load_notes()
    for note in notes:
        if note["id"] == note_id:
            for field, val in body.model_dump(exclude_none=True).items():
                note[field] = val
            save_notes(notes)
            return note
    raise HTTPException(status_code=404, detail="Notiz nicht gefunden")


@app.delete("/api/notes/{note_id}")
def delete_note(note_id: str):
    notes = load_notes()
    note = next((n for n in notes if n["id"] == note_id), None)
    if not note:
        raise HTTPException(status_code=404, detail="Notiz nicht gefunden")
    if note.get("audio_file"):
        audio_path = AUDIO_DIR / note["audio_file"]
        if audio_path.exists():
            audio_path.unlink()
    save_notes([n for n in notes if n["id"] != note_id])
    return {"ok": True}


@app.get("/api/notes/{note_id}/audio")
def get_audio(note_id: str):
    notes = load_notes()
    note = next((n for n in notes if n["id"] == note_id), None)
    if not note or not note.get("audio_file"):
        raise HTTPException(status_code=404, detail="Keine Audio-Datei")
    path = AUDIO_DIR / note["audio_file"]
    if not path.exists():
        raise HTTPException(status_code=404, detail="Audio-Datei nicht gefunden")
    return FileResponse(path, media_type="audio/webm")


@app.get("/api/export/json")
def export_json():
    notes = load_notes()
    return JSONResponse(content=notes, headers={
        "Content-Disposition": "attachment; filename=voice_notes.json"
    })


@app.get("/api/export/mindmap")
def export_mindmap_route():
    notes = load_notes()
    mindmap = export_mindmap(notes)
    return JSONResponse(content=mindmap, headers={
        "Content-Disposition": "attachment; filename=voice_notes_mindmap.json"
    })


@app.post("/api/export/llm-prompt")
def export_llm_route(body: LLMExportRequest):
    notes = load_notes()
    if body.note_ids:
        notes = [n for n in notes if n["id"] in body.note_ids]
    prompt = export_llm_prompt(notes, body.task)
    return PlainTextResponse(content=prompt, headers={
        "Content-Disposition": "attachment; filename=llm_prompt.txt"
    })


@app.post("/api/export/windsurf-prompt")
def export_windsurf_route(body: WindsurfExportRequest):
    notes = load_notes()
    if body.note_ids:
        notes = [n for n in notes if n["id"] in body.note_ids]
    prompt = export_windsurf_prompt(notes, body.goal)
    return PlainTextResponse(content=prompt, headers={
        "Content-Disposition": "attachment; filename=windsurf_prompt.txt"
    })


@app.post("/api/export/markdown")
def export_markdown_route(body: MarkdownExportRequest):
    notes = load_notes()
    if body.note_ids:
        notes = [n for n in notes if n["id"] in body.note_ids]
    md = export_markdown(notes, body.title)
    return PlainTextResponse(content=md, headers={
        "Content-Disposition": f"attachment; filename=ideenarchiv.md"
    })


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8044)
