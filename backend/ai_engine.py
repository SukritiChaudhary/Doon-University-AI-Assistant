"""
Bridge between the Flask backend and the AI (RAG) module.

Switch the AI on with USE_AI=1 (in backend/.env or in the terminal).
The ai/ folder must contain rag.py with:
    answer(question, history=[]) -> str
"""

import logging
import os
import sys

# Optional: read settings from backend/.env
try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
except ImportError:
    pass

# Let Python find the ai/ folder that sits next to backend/
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

USE_AI = os.getenv("USE_AI", "0") == "1"

_answer = None

if USE_AI:
    try:
        from ai.rag import answer as _answer
    except Exception:
        logging.exception("Could not load ai.rag. AI mode is OFF.")
        _answer = None

FALLBACK = "Sorry, I'm having trouble answering right now. Please try again in a moment."


def ai_enabled():
    return _answer is not None


def clean_history(history, limit=6):
    """Keep only the last few valid messages sent by the frontend."""
    if not isinstance(history, list):
        return []

    cleaned = []
    for item in history:
        if (
            isinstance(item, dict)
            and item.get("role") in ("user", "assistant")
            and isinstance(item.get("content"), str)
        ):
            cleaned.append({"role": item["role"], "content": item["content"][:2000]})

    return cleaned[-limit:]


def ai_answer(message, history=None):
    """Always returns a string, never raises."""
    try:
        reply = _answer(message, history=clean_history(history))
        if isinstance(reply, str) and reply.strip():
            return reply
    except Exception:
        logging.exception("AI engine failed")

    return FALLBACK
