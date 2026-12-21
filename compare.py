from extract import extract_info
from llm_extract import extract_with_llm
from llm_client import call_llm

MESSAGES = [
    "meter 48213 showing wrong reading since yesterday, very urgent!",
    "Bill amount is too high this month",
    "No power in our street since morning, meter no: 77120",
    "Want to change my registered mobile number",
    "Smart meter 90551 not sending data to the app",
    "hi my lights r flickering n sometimes there is a spark near the pole!!",
    "Paid the bill twice by mistake, need refund asap",
    "meter number is 3321, display blank. please fix immediately",
    "Power cut again. 3rd time this week. Meter 55102",
    "Thanks for fixing the issue yesterday, all good now",
]

def main():
    for i, msg in enumerate(MESSAGES, 1):
        rules = extract_info(msg)
        try:
            llm = extract_with_llm(msg, call_llm)
        except Exception as e:
            llm = f"FAILED: {e}"
        print(f"\n#{i} MSG:   {msg}\n   RULES: {rules}\n   LLM:   {llm}")


if __name__ == "__main__":
    main()