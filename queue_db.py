# queue_db.py

import sqlite3
import json
import os
from contextlib import closing

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE_DIR, "soc_queue.db")


def get_conn():
    # check_same_thread=False allows multi-process safe usage
    return sqlite3.connect(DB, timeout=30, check_same_thread=False)


def init_db():
    with closing(get_conn()) as conn:
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT,
                processed INTEGER DEFAULT 0
            )
        """)
        conn.commit()


def enqueue_event(event: dict):
    init_db()
    with closing(get_conn()) as conn:
        c = conn.cursor()
        c.execute(
            "INSERT INTO events (data, processed) VALUES (?, 0)",
            (json.dumps(event),)
        )
        conn.commit()


def fetch_event():
    init_db()

    with closing(get_conn()) as conn:
        c = conn.cursor()

        # 🔒 Atomic fetch and lock
        c.execute("""
            UPDATE events
            SET processed = 1
            WHERE id = (
                SELECT id FROM events
                WHERE processed = 0
                ORDER BY id
                LIMIT 1
            )
            RETURNING data
        """)

        row = c.fetchone()
        conn.commit()

        if row:
            return json.loads(row[0])

    return None