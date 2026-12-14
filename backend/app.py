"""
Doon University AI Assistant - Flask backend

POST /chat    {"message": "...", "history": [...]}  ->  {"reply": "..."}
GET  /health  -> which mode is running

Answer modes (picked automatically):
  1. AI mode       USE_AI=1 and ai/rag.py loads fine
  2. Keyword mode  optional: your OLD file saved as app_old.py (+ database.py)
  3. Not ready     a polite message
"""

import logging
import os
import time

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from werkzeug.exceptions import HTTPException

from ai_engine import FALLBACK, ai_answer, ai_enabled

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
log = logging.getLogger("doon")

MAX_MESSAGE_LENGTH = 500
NOT_READY = (
    "The assistant is being upgraded and will be back shortly. "
    "Meanwhile, please visit https://doonuniversity.ac.in/ for information."
)

# Optional old keyword chatbot (your previous app.py renamed to app_old.py)
try:
    from app_old import chat as legacy_chat
except Exception:
    legacy_chat = None


app = Flask(__name__)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0  # always load the newest frontend files

FRONTEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend"))

# "*" is fine while developing. For the live site use, for example:
# ALLOWED_ORIGINS=https://your-domain.com
origins = [o.strip() for o in os.getenv("ALLOWED_ORIGINS", "*").split(",") if o.strip()]
CORS(app, origins=origins)


def current_mode():
    if ai_enabled():
        return "ai"
    if legacy_chat:
        return "keyword"
    return "not_ready"


@app.get("/")
def home():
    # Serve the chat page, so it also opens on a phone: http://<laptop-ip>:5000
    if os.path.exists(os.path.join(FRONTEND_DIR, "index.html")):
        return send_from_directory(FRONTEND_DIR, "index.html")
    return "Doon University AI Assistant backend is running."


@app.get("/health")
def health():
    return jsonify({"status": "ok", "mode": current_mode()})


@app.post("/chat")
def chat():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"reply": "Please send a message."}), 400

    message = data.get("message")

    if not isinstance(message, str) or not message.strip():
        return jsonify({"reply": "Please enter a question."}), 400

    message = message.strip()[:MAX_MESSAGE_LENGTH]
    started = time.perf_counter()
    mode = current_mode()

    if mode == "ai":
        reply = ai_answer(message, data.get("history", []))
    elif mode == "keyword":
        return legacy_chat()
    else:
        reply = NOT_READY

    # Log only the mode, size and time, never the question text
    log.info("chat mode=%s chars=%d time=%.2fs", mode, len(message), time.perf_counter() - started)
    return jsonify({"reply": reply})


@app.get("/<path:filename>")
def frontend_files(filename):
    return send_from_directory(FRONTEND_DIR, filename)


@app.errorhandler(Exception)
def handle_error(error):
    # Normal HTTP errors (404 for /favicon.ico, 405, ...) keep their own status
    if isinstance(error, HTTPException):
        return jsonify({"reply": error.description}), error.code

    log.exception("Unhandled error")
    return jsonify({"reply": FALLBACK}), 500


if __name__ == "__main__":
    app.run(
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "0") == "1",
    )
