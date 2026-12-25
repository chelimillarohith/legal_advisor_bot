# LexCourt AI
Local educational courtroom simulator. React + Django + SQLite + Groq.

## Windows / VS Code setup
Install Python 3.11+ and Node.js 20+. Extract the ZIP and open the folder in VS Code.

Terminal 1 (PowerShell):
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```
Edit backend/.env and enter a NEW Groq API key. Select a model available in your Groq account if the example model is unavailable. Revoke the exposed key in your original file.
```powershell
.\.venv\Scripts\python.exe manage.py makemigrations cases
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```
Terminal 2 (from project root):
```powershell
cd frontend
npm install
npm run dev
```
Open http://localhost:5173. Keep both terminals running.

Courtroom Mode generates an AI opening argument and replies to the human opponent. Judge Mode accepts arguments from both human lawyers. Final judgment uses the entire transcript and marks the case completed. SQLite persists drafts and completed cases. History allows searching and reopening cases. Print / Save PDF uses the browser print dialog. Voice input depends on browser support (try Chrome or Edge); speech may be processed by the browser provider. AI requests send case text to Groq. Use fictional or anonymized cases.

This is a local single-user prototype: no authentication, account settings, production deployment, or verified legal research. Do not expose the server publicly. AI judgments and citations may be incorrect. No live API or browser integration testing was performed in the generation environment.
