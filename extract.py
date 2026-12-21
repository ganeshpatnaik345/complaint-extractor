import re

ISSUE_KEYWORDS = {
    "safety": ["spark", "sparks", "fire", "shock", "exposed wire"],
    "billing": ["bill", "amount", "charged"],
    "outage": ["no power", "outage", "power cut"],
    "meter": ["meter", "reading"],
    "account": ["mobile", "address"],
}
URGENT_WORDS = ["urgent", "immediately", "asap"]


def extract_info(message: str) -> dict:
    text = message.lower()

    issue_type = "other"
    for issue, words in ISSUE_KEYWORDS.items():
        if any(w in text for w in words):
            issue_type = issue
            break

    urgency = 2
    if issue_type == "safety":
        urgency = 5
    elif issue_type == "outage":
        urgency = 4
    elif any(w in text for w in URGENT_WORDS):
        urgency = 4
    elif issue_type in ("billing", "meter"):
        urgency = 3
    elif "thank" in text:
        urgency = 1

    match = re.search(r"meter\D{0,15}(\d{4,6})", text)
    meter_no = match.group(1) if match else None

    return {"issue_type": issue_type, "urgency": urgency, "meter_no": meter_no}