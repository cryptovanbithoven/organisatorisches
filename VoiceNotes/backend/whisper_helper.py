from faster_whisper import WhisperModel
import tempfile
import os

_model = None

def get_model(model_name: str = "medium"):
    global _model
    if _model is None:
        print(f"[Whisper] Loading model '{model_name}' (CPU/int8)...")
        _model = WhisperModel(model_name, device="cpu", compute_type="int8")
        print("[Whisper] Model loaded.")
    return _model

def transcribe_audio(audio_bytes: bytes, model_name: str = "medium") -> str:
    model = get_model(model_name)
    with tempfile.NamedTemporaryFile(suffix=".webm", delete=False) as tmp:
        tmp.write(audio_bytes)
        tmp_path = tmp.name
    try:
        segments, _ = model.transcribe(tmp_path, language="de")
        return " ".join(seg.text.strip() for seg in segments)
    finally:
        os.unlink(tmp_path)
