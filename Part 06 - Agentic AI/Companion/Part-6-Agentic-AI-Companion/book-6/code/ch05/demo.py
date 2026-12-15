from collections import Counter
from dataclasses import dataclass, field


@dataclass
class Search:
    attempts: Counter[str] = field(default_factory=Counter)

    def read(self, term: str) -> str:
        self.attempts[term] += 1
        if term == "loop" and self.attempts[term] == 1:
            raise TimeoutError
        return {"loop": "C2"}.get(term, "")


def fake_model(goal: str, miss: bool) -> str:
    if goal == "steps" and miss:
        return "loop"
    return goal


def critic(draft: str, hit: str) -> str:
    if draft != "See " + hit:
        return "Use the observed ID exactly."
    return ""


def generate(hit: str, feedback: str) -> str:
    return "See " + hit if feedback else "See chapter"


def solve(goal: str, budget: int = 4) -> list[str]:
    index = Search()
    events: list[str] = []
    seen: set[str] = set()
    if not goal.strip():
        return ["ask: which topic?"]
    for _ in range(budget):
        term = fake_model(goal, bool(seen)).strip().casefold()
        if term in seen:
            return events + ["ask: alternate term?"]
        seen.add(term)
        events.append("plan " + term)
        for attempt in range(2):
            try:
                hit = index.read(term)
                break
            except TimeoutError:
                if attempt:
                    return events + ["unavailable"]
                events.append("retry read")
        if hit:
            feedback = ""
            for _ in range(2):
                draft = generate(hit, feedback)
                feedback = critic(draft, hit)
                if not feedback:
                    return events + [draft]
                events.append("revise")
            return events + ["review"]
        events.append("miss")
    return events + ["limit"]


def main() -> None:
    for goal in ("steps", "index", ""):
        print(" | ".join(solve(goal)))
    print("extra tokens", 420 + 80 + 510 + 110)
    print("extra ms", 680 + 970)


if __name__ == "__main__":
    main()
