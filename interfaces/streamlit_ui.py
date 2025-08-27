# interfaces/streamlit_ui.py
import os
import streamlit as st
import re
from core.image_generator import generate_book_image
from core.chatbot import generate_chat_response
from core.text_to_speech import speak

st.set_page_config(page_title="Smart Librarian", page_icon="📚", layout="centered")

st.title("📚 Smart Librarian")
st.write("Pune o întrebare despre teme, interese sau o carte anume.")

with st.sidebar:
    st.subheader("Opțiuni")
    use_tts = st.checkbox("Redă / salvează audio (TTS)", value=False)
    tts_engine = st.selectbox("Motor TTS", ["pyttsx3 (offline)", "gTTS (online)"])
    save_audio = st.checkbox("Salvează în fișier", value=True)
    audio_path = st.text_input("Path fișier audio", value="data/tts_output.mp3")
    st.markdown("---")
    make_image = st.checkbox("Generează imagine pentru recomandare", value=True)
    img_size = st.selectbox(
        "Dimensiune imagine",
        ["1024x1024", "1024x1536", "1536x1024", "auto"],  # 🔥 doar cele suportate
        index=0
    )

prompt = st.text_area("Întrebarea ta:", placeholder="Ex: Vreau o carte despre libertate și control social")
if st.button("Cere recomandare"):
    if not prompt.strip():
        st.warning("Te rog scrie o întrebare.")
    else:
        with st.spinner("Caut…"):
            reply = generate_chat_response(prompt)
        st.markdown(reply)

        if make_image:
            m = re.search(r"Îți recomand cartea:\s\*\*(.+?)\*\*", reply)
            if m:
                rec_title = m.group(1).strip()
                m2 = re.search(r"📝 Scurt rezumat:\n(.+?)\n\n📖 Detalii:", reply, flags=re.S)
                short_synopsis = (m2.group(1).strip() if m2 else rec_title)
                with st.spinner("Generez ilustrația…"):
                    try:
                        img_path = generate_book_image(rec_title, short_synopsis, size=img_size)
                        st.success(f"Imagine salvată: `{img_path}`")
                        st.image(img_path, caption=rec_title, use_container_width=True)
                    except Exception as e:
                        st.warning(f"Nu am putut genera imaginea: {e}")
            else:
                st.info("Nu am putut extrage titlul din răspuns pentru generarea imaginii.")

        if use_tts:
            engine = "pyttsx3" if "pyttsx3" in tts_engine.lower() else "gtts"
            path = audio_path if save_audio else None
            out = speak(reply, engine=engine, save_to=path)
            if out and os.path.exists(out):
                st.success(f"Audio salvat: `{out}`")
                st.audio(out)
