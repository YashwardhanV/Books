import os

import httpx
import numpy as np
from dotenv import load_dotenv
from languages import BOOK, CASES, evaluate


def encode(
    client: httpx.Client, model: str, texts: list[str]
) -> np.ndarray:
    response = client.post(
        "/v1/embeddings",
        json={"model": model, "input": texts},
    )
    response.raise_for_status()
    items = sorted(
        response.json()["data"], key=lambda x: x["index"]
    )
    if [x["index"] for x in items] != list(range(len(texts))):
        raise ValueError("incomplete response")
    rows = np.array([x["embedding"] for x in items], float)
    if rows.ndim != 2 or not np.isfinite(rows).all():
        raise ValueError("invalid response")
    norms = np.linalg.norm(rows, axis=1, keepdims=True)
    if (norms == 0).any() or not np.isfinite(norms).all():
        raise ValueError("invalid length")
    return rows / norms


if __name__ == "__main__":
    load_dotenv()
    texts = [*BOOK, *(q for q, _ in CASES)]
    with httpx.Client(
        base_url="http://127.0.0.1:11434",
        timeout=60,
        trust_env=False,
    ) as client:
        matrix = encode(client, os.environ["EMBED_MODEL"], texts)
    print(len(evaluate(matrix)), "queries")
    print("hits", evaluate(matrix))
