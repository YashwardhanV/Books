import os
from typing import Protocol

from dotenv import load_dotenv
from openai import OpenAI

URLS = {
    "ollama": "http://127.0.0.1:11434/v1/",
    "openai": "https://api.openai.com/v1/",
    "anthropic": "https://api.anthropic.com/v1/",
    "gemini": (
        "https://generativelanguage.googleapis.com/"
        "v1beta/openai/"
    ),
}


class Reader(Protocol):
    def reply(self, question: str) -> str: ...


class Chat:
    def __init__(
        self, client: OpenAI, model: str
    ) -> None:
        self.client = client
        self.model = model

    def reply(self, question: str) -> str:
        result = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": question}
            ],
        )
        item = result.choices[0]
        if (
            item.finish_reason != "stop"
            or not item.message.content
        ):
            raise ValueError("no full answer")
        return item.message.content


def read(reader: Reader) -> str:
    return reader.reply("Reply Ready in one word.")


if __name__ == "__main__":
    load_dotenv()
    name = os.getenv("PROVIDER", "ollama")
    model = os.environ["MODEL"].strip()
    key = (
        "local"
        if name == "ollama"
        else os.environ["MODEL_KEY"]
    )
    if not model or not key.strip():
        raise SystemExit(
            "Check model and credentials"
        )
    with OpenAI(
        base_url=URLS[name],
        api_key=key,
        max_retries=0,
        timeout=30,
    ) as client:
        print(read(Chat(client, model)))
