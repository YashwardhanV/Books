import hashlib
from pathlib import Path
from xml.sax.saxutils import escape

POLICY = Path(__file__).with_name("policy-v1.txt")


def prompt(
    text: str, question: str
) -> list[dict[str, str]]:
    def pair(source: str, query: str) -> str:
        return (
            f"<passage>{escape(source)}</passage>\n"
            f"<question>{escape(query)}</question>"
        )

    rule = POLICY.read_text(encoding="utf-8").strip()
    return [
        {"role": "system", "content": rule},
        {
            "role": "user",
            "content": pair("K8: RAM", "RAM?"),
        },
        {"role": "assistant", "content": "K8"},
        {
            "role": "user",
            "content": pair("K8: RAM", "Disk?"),
        },
        {"role": "assistant", "content": "UNKNOWN"},
        {
            "role": "user",
            "content": pair(text, question),
        },
    ]


if __name__ == "__main__":
    msgs = prompt("S2: x < y & z", "Where is x?")
    print(
        hashlib.sha256(
            msgs[0]["content"].encode()
        ).hexdigest()[:8]
    )
    print(msgs[-1]["content"])
