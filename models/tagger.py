# models/tagger.py
def tag_behavior(event):
    tags = []

    cmd = event["command_line"].lower()
    proc = event["process"].lower()

    if "powershell" in proc and "base64" in cmd:
        tags.append("LOLBIN_Execution")

    if "mimikatz" in cmd:
        tags.append("Credential_Access")

    if "winword" in event["parent_process"].lower():
        tags.append("Phishing_Chain")

    return tags