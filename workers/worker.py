import time
from queue_db import fetch_event
from pipeline import soc_pipeline

print("✅ SOC Worker started. Polling for events...\n")

while True:
    event = fetch_event()
    if event:
        soc_pipeline(event)
    time.sleep(1)