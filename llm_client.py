from dotenv import load_dotenv
import anthropic

load_dotenv()

MODEL = "claude-haiku-5-5"
_client = anthropic.Anthropic(timeout=30.0, max_retries=2)


def call_llm(prompt: str) -> str:
    resp = _client.messages.create(
        model=MODEL,
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}],
    )
    print(f"  [tokens in={resp.usage.input_tokens} out={resp.usage.output_tokens}]")
    return "".join(b.text for b in resp.content if b.type == "text")