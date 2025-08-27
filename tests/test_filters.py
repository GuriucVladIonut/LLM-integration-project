import pytest
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.filters import contains_bad_language

def test_detects_bad_word():
    assert contains_bad_language("Ești un idiot!") is True

def test_ignores_clean_text():
    assert contains_bad_language("Vreau o carte despre magie și prietenie.") is False

def test_case_insensitive():
    assert contains_bad_language("IdIoT mare") is True
