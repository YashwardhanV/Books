from typing import Literal

from pydantic import BaseModel, ConfigDict


class Ticket(BaseModel):
    model_config = ConfigDict(
        extra="forbid", frozen=True, strict=True
    )
    topic: Literal["loop", "plan"]
    source: Literal["C2", "C5"]


def fake_model(ticket: Ticket) -> tuple[str, str]:
    text = {"C2": "Limit turns", "C5": "Revise on a miss"}
    return ticket.source, text[ticket.source]


def supervise(tickets: list[Ticket], slots: int) -> list[str]:
    assigned = {"loop": "C2", "plan": "C5"}
    if len(tickets) > slots:
        return ["over budget"]
    answers: dict[str, str] = {}
    for job in tickets:
        if (
            job.topic in answers
            or assigned[job.topic] != job.source
        ):
            return ["review assignment"]
        ref, claim = fake_model(job)
        if ref != job.source or not claim.strip():
            return ["review result"]
        answers[job.topic] = f"{claim} [{ref}]"
    if set(answers) != set(assigned):
        return ["incomplete"]
    return [answers[k] for k in assigned]


def main() -> None:
    a = Ticket(topic="loop", source="C2")
    b = Ticket(topic="plan", source="C5")
    print(*supervise([b, a], 2), sep="\n")
    print(*supervise([a, a], 2))
    print(*supervise([a, b], 1))
    print(f"all four: {0.95**4:.2%}")


if __name__ == "__main__":
    main()
