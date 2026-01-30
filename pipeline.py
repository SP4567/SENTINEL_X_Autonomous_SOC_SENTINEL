# pipeline.py

import joblib

from data.normalizer import normalize_windows_log
from models.tagger import tag_behavior
from graph.knowledge_graph import KnowledgeGraph
from llm.llm_reasoner import llm_reason
from soar.actions import isolate_host, disable_user
from incident_store import save_incident
from verdict_store import log_verdict  # ✅ add this

# Load trained behavior model (UEBA)
behavior_model = joblib.load("models/behavior.pkl")

# Initialize SOC memory graph (in-memory for now)
graph = KnowledgeGraph()


def soc_pipeline(raw_log):
    try:
        print("\n[+] New Event Received\n")

        # 1️⃣ Normalize raw log
        event = normalize_windows_log(raw_log)
        print("[Normalized Event]:", event)

        # 2️⃣ Detect MITRE/TTP behavior
        tags = tag_behavior(event)
        print("[Behavior Tags]:", tags)

        # 3️⃣ UEBA anomaly score
        anomaly_score = behavior_model.score(event)
        print("[Anomaly Score]:", anomaly_score)

        # 4️⃣ Update Knowledge Graph (SOC memory)
        graph.add_event(event, tags)

        # 5️⃣ SOC Reasoning (LLM)
        verdict, severity = llm_reason(event, tags, anomaly_score)
        print(f"[Verdict]: {verdict} | Severity: {severity}")

        # 6️⃣ ✅ Log verdict to text file (FIX)
        log_verdict(event, tags, anomaly_score, verdict, severity)

        # 7️⃣ Save incident for LLM training data
        save_incident(event, tags, anomaly_score, verdict)

        # 8️⃣ SOAR automated response
        if verdict == "CONFIRMED_THREAT":
            print("\n[SOAR Triggered]")
            isolate_host(event["host"])
            disable_user(event["user"])

        print("\n[✓] Event Processing Complete\n")

    except Exception as e:
        print(f"[ERROR in pipeline]: {e}")


# ---------------------- LOCAL TEST ----------------------

if __name__ == "__main__":
    fake_attack_log = {
        "ComputerName": "HOST-1",
        "TargetUserName": "user1",
        "NewProcessName": "powershell.exe",
        "ParentProcessName": "winword.exe",
        "IpAddress": "10.10.10.5",
        "EventID": 4688,
        "CommandLine": "powershell -enc base64payload mimikatz"
    }

    soc_pipeline(fake_attack_log)