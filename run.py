# run.py
import argparse
import os
import sys
from dotenv import load_dotenv

def run_cli():
    from core.chatbot import generate_chat_response
    print("🤖 Smart Librarian (CLI) — scrie 'exit' pentru a ieși.\n")
    while True:
        try:
            user_input = input("Tu: ")
        except (EOFError, KeyboardInterrupt):
            print("\nLa revedere! 📚")
            break

        if user_input.strip().lower() in {"exit", "quit"}:
            print("La revedere! 📚")
            break
        print()
        print(generate_chat_response(user_input))
        print()

def run_ui():
    # rulează streamlit
    os.system(f"{sys.executable} -m streamlit run interfaces/streamlit_ui.py")

if __name__ == "__main__":
    load_dotenv()
    parser = argparse.ArgumentParser(description="Smart Librarian launcher")
    parser.add_argument("--mode", choices=["cli", "ui"], default="cli", help="Mod rulare")
    args = parser.parse_args()

    if args.mode == "ui":
        run_ui()
    else:
        run_cli()
