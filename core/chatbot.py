import sys
import os

from core.filters import contains_bad_language
from core.rag_engine import semantic_search
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.tools import get_summary_by_title



def generate_chat_response(user_input: str) -> str:
    """Procesează întrebarea utilizatorului, caută cartea și returnează recomandarea + rezumat."""
    if contains_bad_language(user_input):
        return "🙏 Te rog să folosești un limbaj respectuos. Nu pot răspunde la acest mesaj."

    try:
        results = semantic_search(user_input, top_k=1)

        if not results["documents"] or not results["metadatas"]:
            return "Nu am găsit o carte potrivită. Poți formula întrebarea altfel?"

        title = results["metadatas"][0][0]["title"]
        short_summary = results["documents"][0][0]
        detailed_summary = get_summary_by_title(title)

        response = (
            f"📚 Îți recomand cartea: **{title}**\n\n"
            f"📝 Scurt rezumat:\n{short_summary}\n\n"
            f"📖 Detalii:\n{detailed_summary}"
        )
        return response

    except Exception as e:
        return f"Eroare în procesarea întrebării: {e}"


# CLI simplu pentru testare
if __name__ == "__main__":
    print("🤖 Smart Librarian: întreabă despre o carte, temă sau interes.")
    print("Scrie 'exit' pentru a închide.\n")

    while True:
        user_input = input("Tu: ")
        if user_input.lower() in ("exit", "quit"):
            print("Chatbot: Mulțumesc! Spor la citit! 📚")
            break

        reply = generate_chat_response(user_input)
        print(f"\n{reply}\n")
