import json


def jobs(notes: list[str], model: str) -> list[str]:
    rows = []
    for i, note in enumerate(notes):
        body = {
            "model": model,
            "messages": [
                {"role": "user", "content": note}
            ],
        }
        job = {
            "custom_id": f"note-{i}",
            "method": "POST",
            "url": "/v1/chat/completions",
            "body": body,
        }
        rows.append(json.dumps(job))
    return rows


def join(
    ids: list[str], rows: list[tuple[str, str]]
) -> list[str]:
    data = dict(rows)
    if len(data) != len(rows) or len(ids) != len(
        set(ids)
    ):
        raise ValueError("duplicate ID")
    if set(data) != set(ids):
        raise ValueError("missing or unexpected ID")
    return [data[k] for k in ids]


if __name__ == "__main__":
    lines = jobs(["First?", "Second?"], "fixture")
    ids = [
        json.loads(line)["custom_id"]
        for line in lines
    ]
    print(
        join(ids, [("note-1", "B"), ("note-0", "A")])
    )
