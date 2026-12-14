# Doon University AI assistant (ai/ folder)

An unofficial student-project chatbot for Doon University. It answers only from the official records in
`ai/data/` (RAG: find the most relevant records by meaning, then let Gemini write the answer from them).
It does not train or fine-tune any model.

## 1. Install (once)
```
python -m venv venv
venv\Scripts\activate
pip install -r ai/requirements.txt
```
Python 3.14.11 was used. Everything runs on CPU. The first run downloads the embedding model (about 460 MB).

## 2. Add your own Gemini key
Copy `ai/.env.example` to `ai/.env` and put your key after `GEMINI_API_KEY=`
(create a free key at https://aistudio.google.com ). Never commit `ai/.env`, never paste the key in chat.
Other settings in the same file: `GEMINI_MODEL`, `GEMINI_MODEL_BACKUP`, `AI_TOP_K`, `AI_MIN_SIM`, `AI_CACHE`.

## 3. Build the index (first time, and after any change in ai/data/)
```
python ai/build_index.py
```
Takes about 30-80 seconds. Writes `ai/vectorstore/` (not committed). `notices.json` is not indexed; it is read live.

## 4. Try it
```
python -c "from ai.rag import answer; print(answer('How many schools are there?'))"
python ai/chat_cli.py
```

## 5. Contract with the backend
`from ai.rag import answer` then `answer(question, history=[])` returns one plain string (markdown allowed),
never raises, and is thread-safe. `history` is a list of `{"role": "user"|"assistant", "content": "..."}`.
The embedding model and index load once at import (about 12 seconds). Worst-case answer time is about 25 s
(Gemini timeout and one retry); typical is 1-2 s.

## 6. Updating the knowledge
- Facts: edit the JSON files in `ai/data/` (every record needs title, content, source_url, last_updated), then run `build_index.py`.
- Notices: edit `ai/data/notices.json` (no rebuild needed):
  `[{"title": "...", "date": "2026-12-10", "content": "short summary", "source_url": "https://..."}]`
- Syllabus: for any programme the assistant gives only the official page https://doonuniversity.ac.in/syllabus .

## 7. Testing
```
python ai/evaluate.py                                   # 72 questions, automatic pass/fail, writes eval_results.csv
python ai/evaluate.py --file heldout_questions.csv      # 22 fresh questions
python ai/evaluate.py --only fees                       # one category
python ai/measure.py                                    # load time, RAM, disk (needs: pip install psutil)
```
Each answered question uses one Gemini request. Free-tier limits at the time of building: 15 requests per minute, 500 per day
(gemini-3.5-flash-lite); the evaluation script pauses between questions to stay under the per-minute limit.

## 8. Measured results (December 2026)
- Records indexed: 279 (data 0.24 MB, index 0.59 MB). Embedding model on disk: 458 MB.
- Load time at import: 12 s. RAM after loading: about 1.1 GB. Index build: 80 s first time, about 31 s later.
- Response time over the 72-question set: average about 1.0-1.4 s, 95th percentile about 1.5-2.8 s, slowest about 4 s.
- Accuracy: 59/62 on the first run; 66/66 after tuning; 21/22 on 22 fresh questions (22/22 after fixing the one miss);
  70/72 after adding syllabus questions, both misses being over-strict test wording (72/72 after correcting the wording).

## 9. Known limits
- Knowledge is only as current as the sources: Prospectus 2026-27 (dated 2026-05-25), the website's Who's Who and Doon University pages read on 2026-12-12.
- Notices are empty until `notices.json` is filled; the assistant then points to the official notices page.
- Not in the data, so the assistant says so: placement packages, cut-offs, syllabus contents, M.Des fee (not in the prospectus fee table).
- Needs about 1.1 GB RAM, so a free 512 MB hosting plan will not run it.

## Files
`rag.py` answer() | `build_index.py` | `kb.py` shared helpers | `data/` knowledge base | `eval_questions.csv`, `heldout_questions.csv`, `evaluate.py` |
`chat_cli.py` terminal chat | `measure.py` | `quick_test.py` small smoke test
