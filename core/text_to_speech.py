import os

def speak(text: str, engine: str = "pyttsx3", save_to: str | None = None) -> str | None:
    """
    Redă audio pentru text. Dacă save_to e setat, salvează în fișier și returnează path-ul.
    engine: "pyttsx3" (offline) sau "gtts" (necesită conexiune net)
    """
    if not text or not text.strip():
        return None

    if engine.lower() == "gtts":
        try:
            from gtts import gTTS
            tts = gTTS(text=text, lang="ro")
            if save_to is None:
                save_to = os.path.join("data", "tts_output.mp3")
            os.makedirs(os.path.dirname(save_to), exist_ok=True)
            tts.save(save_to)
            return save_to
        except Exception as e:
            print(f"[TTS:gTTS] Eroare: {e}. Revin la pyttsx3…")

    # fallback / default: pyttsx3 (offline)
    try:
        import pyttsx3
        engine = pyttsx3.init()
        # voce/rată (opțional)
        # engine.setProperty('rate', 175)
        if save_to:
            os.makedirs(os.path.dirname(save_to), exist_ok=True)
            engine.save_to_file(text, save_to)
            engine.runAndWait()
            return save_to
        else:
            engine.say(text)
            engine.runAndWait()
            return None
    except Exception as e:
        print(f"[TTS:pyttsx3] Eroare: {e}")
        return None
