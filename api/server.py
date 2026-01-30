# api/server.py

from fastapi import FastAPI
from queue_db import enqueue_event

app = FastAPI()


@app.get("/")
def health():
    return {"status": "SOC API running"}


@app.post("/event")
def ingest_event(raw_log: dict):
    enqueue_event(raw_log)
    return {"status": "queued"}
