from pydantic import BaseModel, ConfigDict, Field


class Report(BaseModel):
    model_config = ConfigDict(
        strict=True, extra="forbid"
    )
    total: int = Field(gt=0)
    passed: int = Field(ge=0)
    unresolved: int = Field(ge=0)
    leaks: int = Field(ge=0)


def decision(r: Report) -> str:
    if (
        r.passed + r.unresolved > r.total
        or r.leaks > r.total
    ):
        raise ValueError("inconsistent counts")
    if r.leaks or r.unresolved:
        return "hold"
    if r.total != 50 or r.passed < 42:
        return "review"
    return "eligible for manual checks"


if __name__ == "__main__":
    for leaks in (1, 0):
        r = Report(
            total=50,
            passed=43,
            unresolved=0,
            leaks=leaks,
        )
        print(f"{r.passed}/{r.total}", decision(r))
