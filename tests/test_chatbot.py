import pytest
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.chatbot import generate_chat_response

def test_generate_chat_response_clean_input(monkeypatch):
    # patch-uim semantic_search ca să nu depindem de embeddings
    from core import chatbot

    def fake_semantic_search(query, top_k=1):
        return {
            "documents": [["O poveste despre libertate și control social."]],
            "metadatas": [[{"title": "1984"}]]
        }

    monkeypatch.setattr(chatbot, "semantic_search", fake_semantic_search)

    reply = generate_chat_response("Vreau o carte despre libertate.")
    assert "1984" in reply
    assert "rezumat" in reply.lower()

def test_generate_chat_response_with_bad_language(monkeypatch):
    from core import chatbot

    def fake_semantic_search(query, top_k=1):
        return {
            "documents": [["test"]],
            "metadatas": [[{"title": "TestBook"}]]
        }

    monkeypatch.setattr(chatbot, "semantic_search", fake_semantic_search)

    reply = generate_chat_response("Ești prost")
    assert "respectuos" in reply
