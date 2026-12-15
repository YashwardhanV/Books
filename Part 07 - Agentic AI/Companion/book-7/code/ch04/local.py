import os

import httpx
from analyse import Proposal
from dotenv import load_dotenv
from runner import run


def suggest() -> Proposal:
    load_dotenv()
    request = {
        "model": os.environ["OLLAMA_MODEL"],
        "temperature": 0,
        "messages": [
            {
                "role": "user",
                "content": (
                    'Return JSON with key "expression". '
                    "Choose sum(minutes) or max(minutes). "
                    "Give the total reading time."
                ),
            }
        ],
        "response_format": {"type": "json_object"},
        "max_tokens": 60,
    }
    reply = httpx.post(
        "http://127.0.0.1:11434/v1/chat/completions",
        json=request,
        timeout=45,
        trust_env=False,
    )
    reply.raise_for_status()
    text = reply.json()["choices"][0]["message"]["content"]
    return Proposal.model_validate_json(text)


if __name__ == "__main__":
    proposal = suggest()
    if proposal.expression != "sum(minutes)":
        raise ValueError("Wrong operation for a total")
    print(run(proposal))
