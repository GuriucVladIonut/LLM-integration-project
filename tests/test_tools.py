import pytest
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.tools import get_summary_by_title, book_summaries_dict

def test_summary_found():
    title = "1984"
    summary = get_summary_by_title(title)
    assert isinstance(summary, str)
    assert "Orwell" in summary or "societate" in summary

def test_summary_not_found():
    summary = get_summary_by_title("Cartea care nu există")
    assert "Nu am găsit" in summary

def test_dict_contains_known_book():
    assert "The Hobbit" in book_summaries_dict
