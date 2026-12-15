import json
import os

from contract import Answer, decode
from dotenv import load_dotenv
from openai import OpenAI


def extract(client: OpenAI, model: str) -> Answer:
    schema = Answer.model_json_schema()
    task = (
        "S2: Ready tasks wait for the CPU.\n"
        "What do ready tasks wait for?\n"
        "Return JSON. Cite S2 if supported. "
        "Else use UNKNOWN, uncertain and an "
        "empty sections_used list."
    )

    def call(hint: str) -> str:
        result = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": "\n".join(
                        [
                            task,
                            json.dumps(schema),
                            hint,
                        ]
                    ),
                }
            ],
            response_format={
                "type": "json_schema",
                "json_schema": {
                    "name": "answer",
                    "schema": schema,
                },
            },
            temperature=0,
        )
        choice = result.choices[0]
        if (
            choice.finish_reason != "stop"
            or choice.message.refusal
        ):
            raise ValueError("no completed answer")
        return choice.message.content or ""

    return decode(call, {"S2"})


if __name__ == "__main__":
    load_dotenv()
    with OpenAI(
        api_key="local",
        base_url="http://127.0.0.1:11434/v1/",
        max_retries=0,
        timeout=45,
    ) as client:
        print(
            extract(
                client, os.environ["MODEL"]
            ).model_dump_json()
        )
