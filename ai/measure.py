"""Print the numbers needed for the project report: load time, RAM, disk sizes.

Run from the project folder:   python ai/measure.py
(For the RAM figure install psutil once:  pip install psutil)
"""
import glob
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def folder_mb(path):
    total = 0
    for root, _dirs, files in os.walk(path):
        for f in files:
            try:
                total += os.path.getsize(os.path.join(root, f))
            except OSError:
                pass
    return total / (1024 * 1024)


t0 = time.time()
from ai import kb, rag  # noqa: E402,F401
load_s = time.time() - t0

print(f"Import time (embedding model + index load): {load_s:.1f} s")
print(f"Records in index: {len(rag._STATE['records'])}")
print(f"ai/data size: {folder_mb(kb.DATA_DIR):.2f} MB")
print(f"ai/vectorstore size: {folder_mb(kb.STORE_DIR):.2f} MB")

home = os.path.expanduser("~")
cache_roots = [os.environ.get("HF_HUB_CACHE"), os.path.join(os.environ.get("HF_HOME", os.path.join(home, ".cache", "huggingface")), "hub")]
for root in [c for c in cache_roots if c]:
    for p in glob.glob(os.path.join(root, "models--*MiniLM*")):
        print(f"Embedding model on disk ({os.path.basename(p)}): {folder_mb(p):.0f} MB")

try:
    import psutil
    rss = psutil.Process(os.getpid()).memory_info().rss / (1024 * 1024)
    print(f"RAM used by this process after loading: {rss:.0f} MB")
except ImportError:
    print("RAM: run 'pip install psutil' and run this script again.")
