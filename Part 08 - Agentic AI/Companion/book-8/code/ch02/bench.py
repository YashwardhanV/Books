from collections import Counter

from pydantic import BaseModel


class Run(BaseModel):
    answer: str
    calls: tuple[str, ...]
    cited: tuple[str, ...] = ()


def fake_model(extra: bool = False) -> Run:
    calls = ("find", "open")
    if extra:
        calls += ("open",)
    return Run(answer="48 h", calls=calls, cited=("voice", "V2"))


def score(run: Run) -> tuple[bool, float, float]:
    need = ("find", "open")
    correct = run.answer == "48 h"
    outcome = correct and run.cited == ("voice", "V2")
    hits = (Counter(need) & Counter(run.calls)).total()
    precision = hits / len(run.calls) if run.calls else 0.0
    ordered = "find" in run.calls
    if ordered:
        start = run.calls.index("find")
        ordered = "open" in run.calls[start + 1 :]
    efficiency = 0.0
    if outcome and ordered:
        efficiency = len(need) / len(run.calls)
    return outcome, precision, efficiency


def gate(run: Run) -> bool:
    return score(run) == (True, 1.0, 1.0)


if __name__ == "__main__":
    for noisy in (False, True):
        sample = fake_model(noisy)
        ok, p, e = score(sample)
        print(f"{ok} {p:.2f} {e:.2f} pass={gate(sample)}")
