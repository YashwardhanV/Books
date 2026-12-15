import os
from pathlib import Path

from dotenv import load_dotenv
from fusion import rerank


class LocalScorer:
    def __init__(self, folder: Path) -> None:
        from sentence_transformers import CrossEncoder

        self.model = CrossEncoder(
            str(folder.resolve(strict=True)),
            local_files_only=True,
            trust_remote_code=False,
        )

    def predict(self, pairs: list[tuple[str, str]]) -> list[float]:
        return [float(x) for x in self.model.predict(pairs)]


if __name__ == "__main__":
    load_dotenv()
    model = LocalScorer(Path(os.environ["RERANK_DIR"]))
    docs = {"A": "Save a reply budget.", "B": "Measure disk use."}
    result = rerank(
        "How much space for my reply?", ["B", "A"], docs, model
    )
    print(len(result), "candidates")
    print(result)
