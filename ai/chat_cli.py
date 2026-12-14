"""Talk to the assistant in the terminal (for trying new questions and for demos).

Run from the project folder:   python ai/chat_cli.py
Commands: 'new' clears the conversation, 'exit' quits.
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

from ai import rag  # noqa: E402

history = []
print("Doon University Assistant. Type your question ('new' = fresh conversation, 'exit' = quit).")
while True:
    try:
        q = input("\nYou: ").strip()
    except (EOFError, KeyboardInterrupt):
        break
    if not q:
        continue
    if q.lower() in ("exit", "quit"):
        break
    if q.lower() == "new":
        history = []
        print("(conversation cleared)")
        continue
    t0 = time.time()
    reply = rag.answer(q, history)
    print(f"\nBot ({time.time() - t0:.1f}s): {reply}")
    history += [{"role": "user", "content": q}, {"role": "assistant", "content": reply}]
    history = history[-6:]
