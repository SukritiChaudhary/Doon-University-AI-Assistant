"""Shared helpers for build_index.py and rag.py: loading the data records and embedding text.

Nothing here talks to the backend or the frontend.
"""
import glob
import json
import os
import threading

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, "data")
STORE_DIR = os.path.join(HERE, "vectorstore")

# Multilingual (English / Hindi), 384 dimensions, runs on CPU.
MODEL_NAME = os.getenv("EMBED_MODEL", "paraphrase-multilingual-MiniLM-L12-v2")
MAX_SEQ_LENGTH = 256  # model default is 128; records are longer than that

# notices.json is read at question time, not indexed.
NOT_INDEXED = {"notices.json"}

_model = None
_model_lock = threading.Lock()
_encode_lock = threading.Lock()


def load_records():
    """Return every record from ai/data/*.json (except notices.json) as a list of dicts."""
    records, seen = [], set()
    for path in sorted(glob.glob(os.path.join(DATA_DIR, "*.json"))):
        name = os.path.basename(path)
        if name in NOT_INDEXED:
            continue
        with open(path, encoding="utf-8") as f:
            items = json.load(f)
        for r in items:
            for key in ("id", "title", "content", "source_url", "last_updated"):
                if not r.get(key):
                    raise ValueError(f"{name}: record {r.get('id')!r} is missing '{key}'")
            if r["id"] in seen:
                raise ValueError(f"Duplicate record id: {r['id']}")
            seen.add(r["id"])
            r = dict(r)
            r["_file"] = name
            records.append(r)
    return records


def record_text(r):
    """The text that gets embedded for a record."""
    return f"{r['title']}. {r['content']}"


def get_model():
    """Load the embedding model once (downloads about 470 MB the first time)."""
    global _model
    if _model is None:
        with _model_lock:
            if _model is None:
                from sentence_transformers import SentenceTransformer
                m = SentenceTransformer(MODEL_NAME)
                m.max_seq_length = MAX_SEQ_LENGTH
                _model = m
    return _model


def embed(texts, batch_size=32):
    """Embed a list of strings. Returns a float32 array of unit-length vectors."""
    model = get_model()
    with _encode_lock:
        vecs = model.encode(list(texts), batch_size=batch_size, normalize_embeddings=True,
                            show_progress_bar=False, convert_to_numpy=True)
    return np.asarray(vecs, dtype=np.float32)
