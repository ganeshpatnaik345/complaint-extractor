from typing import Callable, Literal

from pydantic import BaseModel, Field, ValidationError


class Complaint(BaseModel):
    issue_type: Literal["billing", "outage", "meter", "account", "safety", "other"]
    urgency: int = Field(ge=1, le=5)
    meter_no: str | None = None


PROMPT = """You extract structured data from a customer complaint.
Return ONLY a JSON object, with no explanation, and exactly these fields:
- issue_type: one of "billing", "outage", "meter", "account", "safety", "other"
- urgency: an integer from 1 to 5 using this scale:
  5 = safety hazard (sparks, exposed wires, fire risk)
  4 = outage, or customer demands an immediate fix
  3 = service problem needing correction (billing error, refund)
  2 = routine problem or request
  1 = no action needed (thanks, information only)
- meter_no: the meter number as text, or null if there is none

Complaint: {message}"""


def clean(raw: str) -> str:
    raw = raw.strip()
    if raw.startswith("```"):
        raw = raw.strip("`")
        if raw.startswith("json"):
            raw = raw[4:]
    return raw.strip()


def extract_with_llm(message: str, call_llm: Callable[[str], str],
                     max_retries: int = 2) -> dict:
    base_prompt = PROMPT.format(message=message)
    prompt = base_prompt
    last_error = None
    for _ in range(max_retries + 1):
        raw = call_llm(prompt)
        try:
            return Complaint.model_validate_json(clean(raw)).model_dump()
        except ValidationError as e:
            last_error = e
            prompt = (base_prompt
                      + f"\n\nYour previous answer was invalid: {e}\n"
                        "Return only the corrected JSON.")
    raise ValueError(f"Invalid output after {max_retries + 1} attempts: {last_error}")