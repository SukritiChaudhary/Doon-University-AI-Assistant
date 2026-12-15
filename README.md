# Doon University AI Assistant
 
A chatbot that answers questions about **Doon University** (programmes, schools, departments, admissions, fees, contacts and notices) in **English, Hindi and Hinglish**, using the university's own official data. Every answer comes from that data and ends with a source link. When the data has no answer, the assistant says so instead of guessing.
 
> Unofficial student project. It is not run by Doon University. Please verify important details on [doonuniversity.ac.in](https://doonuniversity.ac.in/).
 
![Python](https://img.shields.io/badge/Python-3.11%2B-blue) ![Flask](https://img.shields.io/badge/Flask-backend-lightgrey) ![JavaScript](https://img.shields.io/badge/JavaScript-vanilla-yellow) ![RAG](https://img.shields.io/badge/AI-RAG%20%2B%20Gemini-4285F4)
 

 
## Features
 
**Assistant (AI)**
- RAG (Retrieval-Augmented Generation): the question is matched to the most relevant official records, and a language model writes the answer using only those records. No model is trained from scratch.
- Understands English, Hindi and Hinglish, and answers in the language of the question.
- Follow-up questions work ("and its eligibility?") because the last messages are sent along.
- Exact counts and lists (for example "how many schools") from precomputed summary records.
- Honest "not available" answers, polite refusal of unrelated questions, and protection against prompt-injection attempts.
 
**Chat interface**
- Sky-blue Doon University theme with logo, light and dark mode.
- Saved chat history with search, markdown replies, clickable source links, copy, regenerate, thumbs up/down and a stop button.
- Voice input (Chrome/Edge), typing animation, offline status, retry on errors.
- Responsive: works on phones (slide-in sidebar, keyboard-aware layout, touch-friendly buttons).
 
**Backend**
- Flask API with input validation, clean JSON errors, configurable CORS, privacy-friendly logs (question text is never logged).
- Three automatic modes: `ai` (RAG), `keyword` (optional old fallback) and `not_ready`. `/health` shows which one is running.
- One-click `start.bat` for Windows.
 
## How it works
 
```
Student -> Frontend (HTML/CSS/JS)
        -> POST /chat {message, history}
        -> Flask backend (backend/app.py)
        -> backend/ai_engine.py            (bridge, never crashes the server)
        -> ai/rag.py  answer(question, history)
              1. find the most relevant records  (multilingual embeddings + cosine similarity)
              2. Gemini writes the answer from only those records
        -> {"reply": "..."} -> shown in the chat with the source link
```
 
The only link between the frontend/backend and the AI is one function, `answer(question, history) -> str`. This kept the two halves independent.
 
## Project structure
 
```
.
├── frontend/          index.html, style.css, script.js, logo.png
├── backend/           app.py, ai_engine.py, requirements.txt, .env.example
├── ai/                RAG engine and data
│   ├── data/          official data as JSON files (programmes, schools, departments, fees, notices, ...)
│   ├── build_index.py builds the search index from data/
│   ├── rag.py         answer(question, history)
│   ├── kb.py          loading, embeddings and search helpers
│   ├── evaluate.py    runs the test questions (eval_questions.csv)
│   ├── quick_test.py, measure.py, chat_cli.py   extra test and measuring tools
│   ├── requirements.txt
│   └── .env.example
├── start.bat          starts everything on Windows
└── .gitignore
```
 
## Requirements
 
- Python 3.11 or newer
- Internet connection (the language model is online; the first run also downloads a ~460 MB embedding model)
- A free Gemini API key from [Google AI Studio](https://aistudio.google.com/)
- About 1.5 GB of free RAM for the AI model
 
## Setup
 
**1. Clone and create a virtual environment** (in the project folder)
 
```bash
git clone <your-repo-url>
cd <your-repo-folder>
python -m venv venv
venv\Scripts\activate          # Mac/Linux: source venv/bin/activate
```
 
If PowerShell says that running scripts is disabled, run once:
`Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`
 
**2. Install packages** (the AI packages are large, this can take 5-15 minutes)
 
```bash
python -m pip install -r backend/requirements.txt
python -m pip install -r ai/requirements.txt
```
 
If a pinned version is not available for your Python version, remove the `==...` part of that line in `ai/requirements.txt` and run the command again.
 
**3. Add your settings**
 
```bash
copy backend\.env.example backend\.env      # Mac/Linux: cp
copy ai\.env.example ai\.env
```
 
- In `backend/.env` set `USE_AI=1`.
- In `ai/.env` paste your key after `GEMINI_API_KEY=` (no quotes, no spaces). Never share or commit this file.
 
**4. Build the search index** (once, and again whenever the data changes)
 
```bash
python ai/build_index.py
```
 
**5. Quick test without the web app**
 
```bash
python -c "from ai.rag import answer; print(answer('How many schools are there?'))"
```
 
## Run
 
**Windows:** double-click `start.bat`. It finds the right virtual environment, waits until the AI model has loaded (20-40 seconds) and opens the chat page.
 
**Any system:**
 
```bash
cd backend
python app.py
```
 
Then open <http://127.0.0.1:5000/>. Check <http://127.0.0.1:5000/health>, which should show `"mode":"ai"`.
 
### Open it on a phone (same Wi-Fi)
 
1. In `backend/.env` set `HOST=0.0.0.0` and restart the backend.
2. On the phone open `http://<your-laptop-ip>:5000/` (use `http://`, not `https://`). `start.bat` prints the IP addresses.
3. Allow Python through the Windows firewall (private networks) when asked. Set `HOST=127.0.0.1` again after the demo.
 
Voice input and some browser features need a secure page, so the microphone is hidden on plain `http://` phone links.
 
### Production server
 
```bash
cd backend
waitress-serve --port=5000 app:app
```
 
## Configuration
 
`backend/.env`
 
| Variable | Default | Meaning |
|---|---|---|
| `USE_AI` | `0` | `1` turns the RAG assistant on |
| `HOST` | `127.0.0.1` | `0.0.0.0` lets other devices on the network connect |
| `PORT` | `5000` | Server port |
| `FLASK_DEBUG` | `0` | `1` enables Flask debug mode (development only) |
| `ALLOWED_ORIGINS` | `*` | Allowed websites for CORS, comma separated |
 
`ai/.env`: `GEMINI_API_KEY` and the Gemini model names. See `ai/.env.example`.
 
## API
 
**`POST /chat`**
 
```json
{
  "message": "How many UG programmes are there?",
  "history": [
    { "role": "user", "content": "..." },
    { "role": "assistant", "content": "..." }
  ]
}
```
 
Response: `{ "reply": "..." }`. `history` is optional (the last 6 messages are used). An empty or invalid message returns `400`.
 
**`GET /health`** returns `{ "status": "ok", "mode": "ai" | "keyword" | "not_ready" }`.
 
## Data
 
The knowledge base lives in `ai/data/` as JSON files (279 records, collected from the official Doon University website and the 2026-27 prospectus). Each record has a title, content and an official source URL.
 
- To change data, edit the JSON file and run `python ai/build_index.py` again.
- Notices are stored in `ai/data/notices.json` and are read at question time, so editing that file is enough (no re-indexing). Each entry has `title`, `date`, `content` and `source_url`.
 
## Testing
 
```bash
python ai/evaluate.py      # runs all test questions and writes a result file
python ai/quick_test.py    # a small batch with answers, time and matched records
```
 
Each question uses one Gemini request, and the free tier has daily and per-minute limits, so run the full evaluation only when needed.
 
## Troubleshooting
 
| Problem | What to do |
|---|---|
| `ModuleNotFoundError: No module named 'flask'` (or `sentence_transformers`) | The packages were installed in a different environment. Run the install commands with the same `venv` that `start.bat` uses |
| `/health` shows `not_ready` or `keyword` | `USE_AI` is not `1`, or `ai/rag.py` failed to load. Read the first error in the terminal |
| Page opens but says "refused to connect" | The AI model is still loading. Wait 20-40 seconds and refresh |
| Answers say "trouble answering" | Check the Gemini key in `ai/.env`, the model name, and your free-tier quota |
| Phone cannot open the page | Same Wi-Fi, `HOST=0.0.0.0`, use `http://`, allow Python in the firewall. On college Wi-Fi try a phone hotspot |
| `Address already in use` | Another copy of the backend is running. Close it (Ctrl+C) and start again |
 
## Limitations
 
- Needs internet and a Gemini key; the free tier has request limits.
- The data is a snapshot of the 2026-27 prospectus and the website. Notices must be refreshed by hand, and their dates are inferred from the file names on the website.
- Some fees, seats or eligibility values are not published for every programme, so the assistant answers "not available".
- It runs locally and is not hosted publicly yet.
 
## Future work
 
- Fetch the latest notices from the university website automatically (with caching).
- Host it on a cloud server with HTTPS and offer it as an installable phone app (PWA).
- Store user feedback (thumbs up/down) to improve answers.
- More data (syllabus, placements, events), Hindi voice input and streaming answers.
 
## Team
 
- **Sukriti Chaudhary** (2472011): frontend, backend and integration
- **Vedansh Uniyal** (2472044): data collection and the AI (RAG) part
 
Doon University, B.Sc. (CSE), 3rd year, 5th semester
 
## Acknowledgements
 
Data comes from the official Doon University website and prospectus. Answers are generated with the Google Gemini API. Embeddings use the `paraphrase-multilingual-MiniLM-L12-v2` model from sentence-transformers.
 
