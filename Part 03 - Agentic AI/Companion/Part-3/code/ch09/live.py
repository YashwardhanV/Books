import os

from dotenv import load_dotenv
from openai import OpenAI
from suite import evaluate


def run(client: OpenAI, model: str) -> list[str]:
    def answer(policy: str, data: str) -> str:
        res = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": policy},
                {"role": "user", "content": data},
            ],
            temperature=0,
        )
        first = res.choices[0]
        if first.finish_reason != "stop":
            return "<incomplete>"
        return first.message.content or "<empty>"

    return evaluate(answer, "v1.txt")


if __name__ == "__main__":
    load_dotenv()
    with OpenAI(
        base_url="http://127.0.0.1:11434/v1/",
        api_key="local",
        timeout=45,
        max_retries=0,
    ) as client:
        print(run(client, os.environ["MODEL"]))
