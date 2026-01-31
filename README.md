# 🛡️ SOCraTes — Autonomous SOC Analyst

> **SOCraTes** is an AI-driven Security Operations Center (SOC) agent that ingests logs, performs behavioral analysis, reasons like a SOC analyst using a custom-trained LLM, and triggers automated response actions.

This project demonstrates how to build a **from-scratch SOC intelligence system** combining:

* Log normalization (SIEM layer)
* UEBA anomaly detection
* MITRE behavior tagging
* Knowledge graph memory
* Custom Security LLM (trained from scratch)
* Automated SOAR actions
* Persistent queue & verdict logging

---

## 🧠 What makes SOCraTes different?

Most SOC tools:

```
Logs → Rules → Alerts
```

SOCraTes does:

```
Logs → Behavior → Context → LLM Reasoning → Verdict → Response → Learning
```

It behaves like a **Tier-1 to Tier-3 SOC analyst**.

---

## 🏗️ Architecture

```
API → Queue(DB) → Worker → SOC Pipeline
      ↓
  Normalize Logs
      ↓
  UEBA Anomaly Model
      ↓
  MITRE Tagging
      ↓
  Knowledge Graph
      ↓
  Security LLM Reasoner
      ↓
  SOAR Response
      ↓
  Verdict + Incident Logging
```

---

## 📁 Project Structure

```
SOC_AGENT/
│
├── api/                # FastAPI ingestion
├── workers/            # SOC processing worker
├── core/               # Queue DB
├── data/               # Log normalizers
├── models/             # Behavior models (UEBA)
├── graph/              # Knowledge graph
├── llm/                # Tokenizer, LLM, reasoner
├── soar/               # Response actions
├── pipeline.py         # SOC brain
├── verdict_logger.py   # Text verdict logs
├── incident_store.py   # Training data store
```

---

## ⚙️ How to Run

### 1️⃣ Create virtual env

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

---

### 2️⃣ Start API

```bash
python -m uvicorn api.server:app --host 127.0.0.1 --port 8000
```

Open:

```
http://127.0.0.1:8000/docs
```

---

### 3️⃣ Start Worker

In another terminal:

```bash
python -m workers.worker
```

---

### 4️⃣ Send test event

Use Swagger UI or:

```powershell
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/event" `
-ContentType "application/json" `
-Body '{ ... }'
```

Watch worker process the event.

---

## 🧪 Training the Security LLM

SOCraTes trains its own reasoning model from incident history.

### Generate incidents

```
python generate_logs.py
```

### Prepare corpus

```
python prepare_llm_data.py
```

### Train tokenizer

```
python llm/train_tokenizer.py
```

### Train LLM

```
python llm/train_llm.py
```

This produces:

```
llm/security_llm.pth
llm/sec_tokenizer.json
```

---

## 📝 Verdict Logging

Every SOC decision is stored in:

```
soc_verdict_log.txt
```

This acts as:

* Audit trail
* Training data
* Incident history

---

## 🔥 Example Detection

| Scenario                     | Verdict          |
| ---------------------------- | ---------------- |
| Word → PowerShell → mimikatz | CONFIRMED_THREAT |
| Explorer → Chrome            | FALSE_POSITIVE   |
| PowerShell web request       | SUSPICIOUS       |

---

## 🚀 Future Upgrades

* Replace NetworkX with Neo4j
* Graph-aware LLM reasoning (ReAct loop)
* Real log ingestion from Sysmon / Windows logs
* Dashboard for SOC visibility
* Model retraining pipeline

---

## 🎯 Purpose

This project demonstrates how to build a **cognitive, autonomous SOC agent** using AI and security engineering principles from scratch.

---

## 🧬 Author

Built as a research-grade experiment in autonomous cyber defense.
