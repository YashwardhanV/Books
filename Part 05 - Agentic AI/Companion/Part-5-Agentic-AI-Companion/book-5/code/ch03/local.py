import os

import httpx
from dotenv import load_dotenv
from judge import grade


def local(system: str, data: str) -> str:
    url = "http://127.0.0.1:11434/v1/chat/completions"
    response = httpx.post(
        url,
        timeout=60,
        json={
            "model": os.environ["OLLAMA_MODEL"],
            "temperature": 0,
            "stream": False,
            "response_format": {
                "type": "json_object"
            },
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": data},
            ],
        },
    )
    response.raise_for_status()
    text = response.json()["choices"][0]["message"][
        "content"
    ]
    if not isinstance(text, str):
        raise ValueError("missing grade")
    return text


if __name__ == "__main__":
    load_dotenv()
    print(
        grade(
            "Loans last 14 days.", "Two weeks.", local
        )
    )
