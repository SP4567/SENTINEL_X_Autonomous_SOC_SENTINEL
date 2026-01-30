import sqlite3
import json

conn = sqlite3.connect("incidents.db")
c = conn.cursor()

c.execute("SELECT event, tags, anomaly, verdict FROM incidents")
rows = c.fetchall()

with open("llm_training_corpus.txt", "w") as f:
    for event, tags, anomaly, verdict in rows:
        event = json.loads(event)
        tags = json.loads(tags)

        text = f"""
Event:
Process: {event['process']}
Parent: {event['parent_process']}
User: {event['user']}
Command: {event['command_line']}

Tags: {tags}
Anomaly: {anomaly}

SOC Verdict: {verdict}
---
"""
        f.write(text)

print("✅ LLM training corpus created.")
