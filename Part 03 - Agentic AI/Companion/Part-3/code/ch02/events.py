import json
from collections.abc import Iterable, Iterator


def pieces(lines: Iterable[str]) -> Iterator[str]:
    data: list[str] = []
    stopped = False
    for line in lines:
        if line:
            if line.startswith("data:"):
                data.append(
                    line[5:].removeprefix(" ")
                )
            elif line == "data":
                data.append("")
            continue
        if not data:
            continue
        payload = "\n".join(data)
        data.clear()
        if payload == "[DONE]" and stopped:
            return
        if payload == "[DONE]":
            raise ValueError("no stop")
        event = json.loads(payload)
        if "error" in event:
            raise ValueError("upstream error")
        for choice in event["choices"]:
            if stopped or choice["index"] != 0:
                raise ValueError("unexpected choice")
            if text := choice["delta"].get("content"):
                yield text
            reason = choice.get("finish_reason")
            if reason is not None:
                if reason != "stop":
                    raise ValueError("incomplete")
                stopped = True
    raise ValueError("lost stream")


def frame(text: str, end: bool) -> list[str]:
    item = {
        "index": 0,
        "delta": {"content": text},
        "finish_reason": "stop" if end else None,
    }
    return [
        "data: " + json.dumps({"choices": [item]}),
        "",
    ]


if __name__ == "__main__":
    lines = [": ping", ""] + frame("Re", False)
    lines += frame("ady", True) + ["data: [DONE]", ""]
    print(list(pieces(lines)))
