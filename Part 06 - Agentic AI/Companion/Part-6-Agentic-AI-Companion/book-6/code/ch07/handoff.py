from dataclasses import dataclass
from typing import Literal

type Role = Literal["guide", "reader"]


@dataclass(frozen=True)
class Job:
    topic: str
    owner: Role
    transfers: int = 0


def fake_model(job: Job) -> Role | None:
    if job.topic == "unknown":
        return "reader" if job.owner == "guide" else "guide"
    if job.owner == "guide":
        return "reader"
    return None


def handle(topic: str) -> str:
    job = Job(topic, "guide")
    path = [job.owner]
    for _ in range(3):
        target = fake_model(job)
        if target is None:
            return " / ".join(path + ["done"])
        if target in path:
            return " / ".join(path + ["clarify"])
        job = Job(topic, target, job.transfers + 1)
        path.append(job.owner)
    return "limit"


if __name__ == "__main__":
    print(handle("loop"))
    print(handle("unknown"))
