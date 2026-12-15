from dataclasses import dataclass, field


@dataclass
class Meter:
    left: int = 900
    cache: dict[tuple[str, str, str], str] = field(
        default_factory=dict
    )


def fake_model(q: str, large: bool) -> str:
    if q == "duration":
        return "48 h"
    if q == "compare" and large:
        return "48 h versus 7 d"
    return ""


def ask(m: Meter, user: str, rev: str, q: str) -> tuple[str, int]:
    key = (user, rev, q)
    if key in m.cache:
        return m.cache[key], 0
    used = 0
    for large, units in ((False, 100), (True, 300)):
        if units > m.left:
            return "limit", used
        m.left -= units
        used += units
        answer = fake_model(q, large)
        if answer:
            m.cache[key] = answer
            return answer, used
    return "unknown", used


if __name__ == "__main__":
    meter = Meter()
    for query in ("duration", "compare", "duration", "other"):
        print(*ask(meter, "A", "r2", query))
    print("remaining", meter.left)
