# data/normalizer.py
from datetime import datetime

def normalize_windows_log(raw):
    return {
        "timestamp": datetime.utcnow().isoformat(),
        "host": raw.get("ComputerName"),
        "user": raw.get("TargetUserName"),
        "process": raw.get("NewProcessName"),
        "parent_process": raw.get("ParentProcessName"),
        "ip_src": raw.get("IpAddress"),
        "event_type": raw.get("EventID"),
        "command_line": raw.get("CommandLine", "")
    }

def normalize_linux_log(raw):
    return {
        "timestamp": raw.get("timestamp"),
        "host": raw.get("host"),
        "user": raw.get("user"),
        "process": raw.get("process"),
        "parent_process": raw.get("ppid"),
        "event_type": raw.get("event_type"),
        "command_line": raw.get("cmd")
    }
