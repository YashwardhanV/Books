import numpy as np

BOOK = (
    "Reserve space for the reply.",
    "Restart the session.",
    "Measure a vector's length.",
)
CASES = (
    ("How much room for a reply?", 0),
    ("जवाब के लिए कितनी जगह रखें?", 0),
    ("reply ke liye kitni jagah?", 0),
    ("session फिर कैसे शुरू करें?", 1),
    ("vector ki length?", 2),
)


class FakeEncoder:
    def encode(self, texts: list[str]) -> np.ndarray:
        labels = {
            **{t: i for i, t in enumerate(BOOK)},
            **{t: i for t, i in CASES},
        }
        labels[CASES[2][0]] = 1
        return np.eye(3)[[labels[t] for t in texts]]


def evaluate(vectors: np.ndarray) -> list[bool]:
    docs, queries = vectors[:3], vectors[3:]
    guesses = (queries @ docs.T).argmax(axis=1)
    return [
        int(g) == target
        for g, (_, target) in zip(guesses, CASES, strict=True)
    ]


if __name__ == "__main__":
    texts = [*BOOK, *(q for q, _ in CASES)]
    hits = evaluate(FakeEncoder().encode(texts))
    print(hits)
    print(f"{sum(hits)}/{len(hits)}")
