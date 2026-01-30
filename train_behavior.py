from models.behavior import BehaviorModel

# Fake historical normal events (simulate clean environment)
normal_events = [
    {
        "process": "explorer.exe",
        "parent_process": "winlogon.exe",
        "command_line": ""
    },
    {
        "process": "chrome.exe",
        "parent_process": "explorer.exe",
        "command_line": ""
    },
    {
        "process": "outlook.exe",
        "parent_process": "explorer.exe",
        "command_line": ""
    }
] * 500

model = BehaviorModel()
model.train(normal_events)

import joblib
joblib.dump(model, "models/behavior.pkl")

print("Behavior model trained and saved.")