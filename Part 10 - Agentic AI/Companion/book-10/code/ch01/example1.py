from pydantic import BaseModel, ConfigDict


class Record(BaseModel):
    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid"
    )


class Task(Record):
    seconds: int
    verified: bool


def report(tasks: list[Task]) -> str:
    if not tasks or any(t.seconds < 0 for t in tasks):
        raise ValueError("invalid sample")
    hits = sum(t.verified and t.seconds <= 120 for t in tasks)
    return f"{hits}/{len(tasks)} verified in time"


def main() -> None:
    rows = [(85, True), (120, True), (75, False), (201, True)]
    print(report([Task(seconds=s, verified=v) for s, v in rows]))


if __name__ == "__main__":
    main()
