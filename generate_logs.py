import random
from pipeline import soc_pipeline

processes = [
    ("chrome.exe", "explorer.exe", ""),
    ("outlook.exe", "explorer.exe", ""),
    ("powershell.exe", "winword.exe", "powershell -enc base64 mimikatz"),
    ("powershell.exe", "explorer.exe", "Invoke-WebRequest"),
    ("cmd.exe", "explorer.exe", "whoami"),
]

for i in range(1000):
    proc, parent, cmd = random.choice(processes)

    fake_log = {
        "ComputerName": f"HOST-{random.randint(1,5)}",
        "TargetUserName": f"user{random.randint(1,5)}",
        "NewProcessName": proc,
        "ParentProcessName": parent,
        "IpAddress": "10.10.10.5",
        "EventID": 4688,
        "CommandLine": cmd
    }

    soc_pipeline(fake_log)

print("✅ Generated 1000 SOC events")
