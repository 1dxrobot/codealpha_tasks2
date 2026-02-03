import re

def extract_email_artifacts(raw_email):
    artifacts = {
        "urls": re.findall(r"http[s]?://\S+", raw_email),
        "domains": re.findall(r"@([a-zA-Z0-9.-]+)", raw_email),
        "suspicious_phrases": bool(re.search(r"urgent|verify|suspended|immediately", raw_email, re.I))
    }
    return artifacts
