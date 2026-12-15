from typing import Protocol

from pydantic import BaseModel, Field


class Plan(BaseModel):
    standalone: str = Field(min_length=1)
    alternatives: list[str] = Field(max_length=2)
    hypothesis: str = Field(max_length=500)


class Planner(Protocol):
    def plan(self, question: str, focus: str) -> Plan: ...


class FakePlanner:
    def plan(self, question: str, focus: str) -> Plan:
        return Plan(
            standalone=f"{question} ({focus})",
            alternatives=["Relay E_17 recovery", "Retry E_18"],
            hypothesis="Relay E_17 may allow three retries.",
        )


def views(
    model: Planner, q: str, focus: str, anchor: str
) -> tuple[list[str], str]:
    plan = model.plan(q, focus)
    proposed = [plan.standalone, *plan.alternatives]
    accepted = [
        t for t in proposed if anchor in t.split() and t.strip()
    ]
    return list(dict.fromkeys([q, *accepted])), plan.hypothesis


if __name__ == "__main__":
    searches, hypo = views(
        FakePlanner(), "Retry E_17 now?", "Relay", "E_17"
    )
    print(searches)
    print("vector input only:", hypo)
