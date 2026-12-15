import json
from collections.abc import Iterable


def consume(
    lines: Iterable[str],
) -> tuple[str, list[str], str]:
    text = ""
    refs: list[str] = []
    name = ""
    data: str | None = None
    for line in lines:
        if line.startswith("event: "):
            if name:
                raise ValueError("duplicate event")
            name = line[7:]
        elif line.startswith("data: "):
            if data is not None:
                raise ValueError("duplicate data")
            data = json.loads(line[6:])
            if not isinstance(data, str):
                raise ValueError("expected text")
        elif line == "" and name and data is not None:
            if name == "delta":
                text += data
            elif name == "cite":
                refs.append(data)
            elif name == "done" and data == "ok":
                return text, refs, "complete"
            elif name == "error":
                return text, [], "failed"
            else:
                raise ValueError("unexpected event")
            name, data = "", None
        else:
            raise ValueError("unexpected line")
    return text, [], "interrupted"


if __name__ == "__main__":
    lines = [
        "event: delta",
        'data: "14 days."',
        "",
        "event: cite",
        'data: "a2"',
        "",
        "event: done",
        'data: "ok"',
        "",
    ]
    print(consume(lines))
    print(consume(lines[:-1]))
