# verdict_logger.py

import os
from datetime import datetime
import json

LOG_FILE = "soc_verdict_log.txt"


def log_verdict(event, tags, anomaly, verdict, severity):
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "host": event["host"],
        "user": event["user"],
        "process": event["process"],
        "parent": event["parent_process"],
        "command": event["command_line"],
        "tags": tags,
        "anomaly": anomaly,
        "verdict": verdict,
        "severity": severity
    }

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")