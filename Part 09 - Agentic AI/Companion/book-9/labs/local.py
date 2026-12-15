"""One local request or a small bounded concurrency measurement."""

import json
import os
import time
from concurrent.futures import ThreadPoolExecutor
from math import ceil
from typing import Any
from urllib.request import ProxyHandler, Request, build_opener

from dotenv import load_dotenv
from pydantic import ValidationError

from records import Card


def call(url: str, model: str, prompt: str) -> dict[str, Any]:
    if url not in {
        "http://127.0.0.1:11434/v1",
        "http://127.0.0.1:8000/v1",
    }:
        raise ValueError("use one of the local lab endpoints")
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0,
        "max_tokens": 96,
        "stream": False,
    }
    req = Request(
        url + "/chat/completions",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    start = time.perf_counter()
    with build_opener(ProxyHandler({})).open(
        req, timeout=90
    ) as response:
        data = json.load(response)
    elapsed = time.perf_counter() - start
    text = data["choices"][0]["message"]["content"]
    try:
        Card.model_validate_json(text)
        valid = True
    except ValidationError:
        valid = False
    return {
        "seconds": round(elapsed, 5),
        "valid_shape": valid,
        "response": text,
        "usage": data.get("usage"),
    }


def main() -> None:
    load_dotenv()
    url = os.getenv("BASE_URL", "http://127.0.0.1:11434/v1")
    model = os.environ["LOCAL_MODEL"]
    n = int(os.getenv("REQUESTS", "1"))
    workers = int(os.getenv("WORKERS", "1"))
    if not 1 <= workers <= min(n, 8) or n > 100:
        raise ValueError(
            "use 1..8 workers and at most 100 requests"
        )
    prompt = (
        "Make one precise study card from the extract. "
        "Return JSON with front and back strings only. "
        "Preserve conditions and units.\nExtract:\n"
        "A spoken lesson resumes from a voice checkpoint for 48 hours."
    )
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = [
            pool.submit(call, url, model, prompt) for _ in range(n)
        ]
        records = []
        for job in jobs:
            try:
                r = job.result()
                records.append(r)
                print(json.dumps(r))
            except Exception as e:
                print(json.dumps({"failed": type(e).__name__}))
    seconds = time.perf_counter() - start
    times = sorted(r["seconds"] for r in records)
    print(
        json.dumps(
            {
                "wall": seconds,
                "failed": n - len(records),
                "p95_success": times[ceil(0.95 * len(times)) - 1]
                if times
                else None,
            }
        )
    )


if __name__ == "__main__":
    main()
