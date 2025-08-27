# core/backend.py
import os
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from core.chatbot import generate_chat_response
from core.tools import get_summary_by_title
from core.image_generator import generate_book_image
from core.text_to_speech import speak

app = FastAPI(title="Smart Librarian API")

# CORS pentru frontend (React la 5173)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AskRequest(BaseModel):
    question: str

class TTSRequest(BaseModel):
    text: str
    engine: str = "pyttsx3"
    filename: str = "tts_output.mp3"

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/ask")
def ask(req: AskRequest):
    reply = generate_chat_response(req.question)
    return {"answer": reply}

@app.get("/summary/{title}")
def summary(title: str):
    return {"title": title, "summary": get_summary_by_title(title)}

@app.get("/image/{title}")
def image(title: str, synopsis: str = Query("carte recomandată")):
    """Generează o imagine pentru carte și o returnează ca fișier"""
    path = generate_book_image(title, synopsis, size="1024x1024")
    return FileResponse(path, media_type="image/png", filename=os.path.basename(path))

@app.post("/tts")
def tts(req: TTSRequest):
    """Transformă text în audio și returnează fișierul MP3"""
    path = speak(req.text, engine=req.engine, save_to=req.filename)
    if path:
        return FileResponse(path, media_type="audio/mpeg", filename=os.path.basename(path))
    return {"error": "Nu s-a putut genera audio"}
