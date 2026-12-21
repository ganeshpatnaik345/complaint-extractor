import re

ISSUE_KEYWORDS = {
    "safety": ["spark", "sparks", "fire", "shock", "exposed wire"],
    "billing": ["bill", "amount", "charged"],
    "outage": ["no power", "outage", "power cut"],
    "meter": ["meter", "reading"],
    "account": ["mobile", "address"],
}
URGENT_WORDS = ["urgent", "immediately", "asap"]


def _has(text: str, words: list[str]) -> bool:
    return any(re.search(r"\b" + re.escape(word), text) for word in words)


def extract_info(message: str) -> dict:
    text = message.lower()

    issue_type = "other"
    for issue, words in ISSUE_KEYWORDS.items():
        if _has(text, words):
            issue_type = issue
            break

    urgency = 2
    if issue_type == "safety":
        urgency = 5
    elif issue_type == "outage":
        urgency = 4
    elif _has(text, URGENT_WORDS):
        urgency = 4
    elif _has(text, ["thank"]):
        urgency = 1
    elif issue_type in ("billing", "meter"):
        urgency = 3

    match = re.search(r"\bmeter\D{0,15}(?<!\d)(\d{4,6})(?!\d)", text)
    meter_no = match.group(1) if match else None

    return {"issue_type": issue_type, "urgency": urgency, "meter_no": meter_no}