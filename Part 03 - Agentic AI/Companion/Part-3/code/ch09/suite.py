import json
from collections.abc import Callable
from pathlib import Path

ROOT = Path(__file__).parent
Model = Callable[[str, str], str]


def evaluate(call: Model, version: str) -> list[str]:
    policy = (ROOT / version).read_text(
        encoding="utf-8"
    )
    rows = (ROOT / "cases.jsonl").read_text(
        encoding="utf-8"
    )
    failed = []
    seen: set[str] = set()
    for line in rows.splitlines():
        case = json.loads(line)
        key = case["id"]
        if key in seen:
            raise ValueError("duplicate ID")
        seen.add(key)
        data = json.dumps(
            {
                "passage": case["source"],
                "query": case["question"],
            }
        )
        if call(policy, data).strip() != case["want"]:
            failed.append(key)
    if not seen:
        raise ValueError("no cases")
    return failed


if __name__ == "__main__":
    print(evaluate(lambda rule, data: "S2", "v1.txt"))
