# 📚 Smart Librarian

Smart Librarian este un chatbot AI bazat pe **RAG (Retrieval-Augmented Generation)** care recomandă cărți în funcție de interesele utilizatorului și oferă rezumate detaliate.  
Include și funcționalități extra precum **Text-to-Speech (TTS)**, **Speech-to-Text (STT)** și **generare de imagini** pentru cărțile recomandate.

---

## 🔧 Cerințe preliminare

- Python **3.10+**
- Cheie API de la [OpenAI](https://platform.openai.com/) (`OPENAI_API_KEY`)
- pip instalat

---

## ⚙️ Instalare și build

1.Creează și activează un mediu virtual:

python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate
Instalează dependențele:

pip install -r requirements.txt
Creează fișierul .env în root:

OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx \
OPENAI_EMBEDDING_MODEL=text-embedding-3-small \
OPENAI_TRANSCRIBE_MODEL=whisper-1 \
OPENAI_IMAGE_MODEL=gpt-image-1 \
CHROMA_COLLECTION=book_summaries \
CHROMA_PATH=data/embeddings 
▶️ Rulare
1. Modul CLI
bash
Copy
Edit
python run.py --mode cli
Exemplu de interacțiune:

🤖 Smart Librarian: întreabă despre o carte, temă sau interes.
Tu: Vreau o carte despre libertate și control social
📚 Îți recomand cartea: 1984 \
📝 Scurt rezumat: ...\
📖 Detalii: ...

2. Modul UI (Streamlit)
python run.py --mode ui
Se deschide automat în browser la: http://localhost:8501

3. Modul API (FastAPI)
uvicorn core.backend:app --reload --port 8000
Endpoint-uri disponibile:

GET /health → status server

POST /ask → recomandare carte + rezumat

GET /summary/{title} → rezumat complet pentru titlu

GET /image/{title} → imagine generată

POST /tts → fișier MP3 generat din text

🧪 Testare\
Rulează testele unitare:

pytest -v# LLM-integration-project
# LLM-integration-project
