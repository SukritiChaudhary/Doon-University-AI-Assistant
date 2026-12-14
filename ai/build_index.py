"""Rebuild the search index from ai/data/*.json.

Run from the project folder:   python ai/build_index.py

Run it again whenever anything in ai/data/ changes (except notices.json, which is read live).
The first run downloads the embedding model (about 470 MB); later runs reuse it.
"""
import hashlib
import json
import os
import sys
import time

import numpy as np

try:
    from . import kb
except ImportError:  # run as a plain script: python ai/build_index.py
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import kb


def main(embed_fn=None):
    started = time.time()
    records = kb.load_records()
    if not records:
        print("No records found in ai/data/. Nothing to index.")
        return 1
    texts = [kb.record_text(r) for r in records]
    print(f"Loaded {len(records)} records from {kb.DATA_DIR}")

    print("Embedding (the first run downloads the model, please wait)...")
    emb = (embed_fn or kb.embed)(texts)
    emb = np.asarray(emb, dtype=np.float32)
    assert emb.shape[0] == len(records)

    os.makedirs(kb.STORE_DIR, exist_ok=True)
    np.save(os.path.join(kb.STORE_DIR, "embeddings.npy"), emb)
    keep = ("id", "title", "content", "source_url", "last_updated", "type", "kind", "_file")
    with open(os.path.join(kb.STORE_DIR, "records.json"), "w", encoding="utf-8") as f:
        json.dump([{k: r.get(k) for k in keep} for r in records], f, ensure_ascii=False)
    digest = hashlib.sha256("".join(texts).encode("utf-8")).hexdigest()[:16]
    with open(os.path.join(kb.STORE_DIR, "meta.json"), "w", encoding="utf-8") as f:
        json.dump({"model": kb.MODEL_NAME, "records": len(records), "dim": int(emb.shape[1]),
                   "built_at": time.strftime("%Y-%m-%d %H:%M:%S"), "data_hash": digest}, f, indent=2)

    size_kb = os.path.getsize(os.path.join(kb.STORE_DIR, "embeddings.npy")) / 1024
    print(f"Done in {time.time() - started:.1f}s: {len(records)} records, "
          f"{emb.shape[1]} dimensions, embeddings file {size_kb:.0f} KB -> {kb.STORE_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
