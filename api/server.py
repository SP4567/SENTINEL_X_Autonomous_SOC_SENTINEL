# api/server.py

import json
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from queue_db import enqueue_event  # ✅ correct import

app = FastAPI()


# 🛡️ Dashboard (frontend)
@app.get("/", response_class=HTMLResponse)
def dashboard():
    with open("api/templates/dashboard.html", "r", encoding="utf-8") as f:
        return f.read()


# 📥 Event ingestion endpoint
@app.post("/event")
def ingest_event(raw_log: dict):
    enqueue_event(raw_log)
    return {"status": "queued"}


# 📜 Verdict history for frontend
@app.get("/verdicts")
def get_verdicts():
    verdicts = []

    try:
        with open("soc_verdict_log.txt", "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    verdicts.append(json.loads(line))
                except json.JSONDecodeError:
                    # skip bad/corrupted lines
                    continue
    except FileNotFoundError:
        pass

    return verdicts[::-1]


# ❤️ Health check
@app.get("/health")
def health():
    return {"status": "SOC API running"}
