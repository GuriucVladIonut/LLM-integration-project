# core/image_generator.py
import os
import base64
from typing import Optional
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

IMAGE_MODEL = os.getenv("OPENAI_IMAGE_MODEL", "gpt-image-1")

def _build_prompt(title: str, synopsis: str) -> str:
    """
    Prompt concis pentru o imagine de copertă/ilustrație.
    Evită elemente protejate (logo-uri/fețe reale).
    """
    style = (
        "Clean, modern book cover illustration, high detail, dramatic lighting, "
        "no text on image, no real logos, no copyrighted characters."
    )
    return (
        f"Book title idea: {title}. "
        f"Theme synopsis: {synopsis}. "
        f"Create a single striking cover-style illustration that reflects the core themes. {style}"
    )

def generate_book_image(
    title: str,
    synopsis: str,
    out_dir: str = "data/images",
    size: str = "1024x1024",
    filename: Optional[str] = None,
) -> str:
    """
    Generează o imagine (PNG) pentru carte și o salvează local.
    Returnează path-ul fișierului salvat.
    """
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    os.makedirs(out_dir, exist_ok=True)
    if not filename:
        safe_title = "".join(c for c in title if c.isalnum() or c in (" ", "_", "-")).strip().replace(" ", "_")
        filename = f"{safe_title or 'book'}_{size.replace('x','-')}.png"
    out_path = os.path.join(out_dir, filename)

    prompt = _build_prompt(title, synopsis)
    try:
        result = client.images.generate(
            model=IMAGE_MODEL,
            prompt=prompt,
            size=size,
            n=1,
        )
        b64 = result.data[0].b64_json
        with open(out_path, "wb") as f:
            f.write(base64.b64decode(b64))
        return out_path
    except Exception as e:
        raise RuntimeError(f"Eroare la generarea imaginii: {e}") from e


if __name__ == "__main__":
    # Test manual rapid
    p = generate_book_image("1984", "Dystopian control, surveillance, truth vs propaganda.")
    print("Imagine salvată la:", p)
