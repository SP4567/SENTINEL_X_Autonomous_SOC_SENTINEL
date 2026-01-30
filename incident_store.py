# incident_store.py

import sqlite3
import json

DB = "incidents.db"


def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event TEXT,
            tags TEXT,
            anomaly REAL,
            verdict TEXT
        )
    """)
    conn.commit()
    conn.close()


def save_incident(event, tags, anomaly, verdict):
    init_db()  # ensures table always exists
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute(
        "INSERT INTO incidents (event, tags, anomaly, verdict) VALUES (?, ?, ?, ?)",
        (json.dumps(event), json.dumps(tags), anomaly, verdict)
    )
    conn.commit()
    conn.close()