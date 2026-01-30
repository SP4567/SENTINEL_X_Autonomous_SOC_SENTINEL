# llm/llm_reasoner.py

import torch
from tokenizers import Tokenizer
from llm.security_llm import SecurityLLM

tokenizer = Tokenizer.from_file("llm/sec_tokenizer.json")

model = SecurityLLM(vocab_size=tokenizer.get_vocab_size())
model.load_state_dict(torch.load("llm/security_llm.pth", map_location="cpu"))
model.eval()


def llm_reason(event, tags, anomaly_score):
    text = f"""
Process: {event['process']}
Parent: {event['parent_process']}
User: {event['user']}
Command: {event['command_line']}
Tags: {tags}
Anomaly: {anomaly_score}
SOC Verdict:
"""

    ids = tokenizer.encode(text).ids
    x = torch.tensor(ids).unsqueeze(0)

    with torch.no_grad():
        out = model(x)

    # look at last token prediction
    last_logits = out[0, -1]
    pred_id = torch.argmax(last_logits).item()
    word = tokenizer.decode([pred_id]).upper()

    if "CONFIRMED" in word:
        return "CONFIRMED_THREAT", "High"
    elif "SUSPICIOUS" in word:
        return "SUSPICIOUS", "Medium"
    else:
        return "FALSE_POSITIVE", "Low"
