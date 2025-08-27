# core/filters.py

import re

# Listă de cuvinte ofensatoare (poți adăuga mai multe)
BAD_WORDS = {
    "prost", "idiot", "drac", "naiba", "urât", "nesimțit", "fmm", "pula", "cur", "bou",
    "fuck", "shit", "bitch", "asshole", "damn", "crap", "nigger", "cunt", "retard"
}

def normalize_text(text: str) -> str:
    """Normalizează textul pentru comparare: lowercase și fără diacritice."""
    import unicodedata
    text = text.lower()
    text = unicodedata.normalize("NFD", text)
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    return text

def contains_bad_language(user_input: str) -> bool:
    """Verifică dacă inputul conține cuvinte ofensatoare."""
    normalized = normalize_text(user_input)
    words = re.findall(r"\b\w+\b", normalized)

    for word in words:
        if word in BAD_WORDS:
            return True
    return False
