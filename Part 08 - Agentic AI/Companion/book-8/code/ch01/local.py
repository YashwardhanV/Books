import json
import os
from http.client import HTTPConnection


def route() -> str:
    model = os.environ["OLLAMA_MODEL"]
    body = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": (
                    "Choose voice, greet or clarify. "
                    "Reply with only that word. "
                    "How long is a voice checkpoint kept?"
                ),
            }
        ],
        "temperature": 0,
        "stream": False,
        "max_tokens": 32,
    }
    client = HTTPConnection("127.0.0.1", 11434, timeout=30)
    try:
        client.request(
            "POST",
            "/v1/chat/completions",
            json.dumps(body),
            {"Content-Type": "application/json"},
        )
        reply = client.getresponse()
        if reply.status != 200:
            raise RuntimeError(f"HTTP {reply.status}")
        raw = json.loads(reply.read(65536))
        word = raw["choices"][0]["message"]["content"]
        if isinstance(word, str):
            word = word.strip().lower()
            if word in {"voice", "greet"}:
                return word
        return "clarify"
    finally:
        client.close()


if __name__ == "__main__":
    print(route())
