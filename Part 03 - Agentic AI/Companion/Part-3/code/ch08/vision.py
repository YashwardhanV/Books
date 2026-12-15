import base64
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


def read(
    client: OpenAI, model: str, file: Path
) -> str:
    if file.stat().st_size > 4_000_000:
        raise ValueError("large image")
    data = file.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("expected PNG")
    url = (
        "data:image/png;base64,"
        + base64.b64encode(data).decode()
    )
    prompt = (
        "Copy the total line exactly or say UNKNOWN."
    )
    result = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {"url": url},
                    },
                ],
            }
        ],
    )
    choice = result.choices[0]
    if (
        choice.finish_reason != "stop"
        or not choice.message.content
    ):
        raise ValueError("incomplete reading")
    return choice.message.content


if __name__ == "__main__":
    load_dotenv()
    with OpenAI(
        base_url="http://127.0.0.1:11434/v1/",
        api_key="local",
        timeout=90,
        max_retries=0,
    ) as client:
        print(
            read(
                client,
                os.environ["VISION_MODEL"],
                Path(sys.argv[1]),
            )
        )
