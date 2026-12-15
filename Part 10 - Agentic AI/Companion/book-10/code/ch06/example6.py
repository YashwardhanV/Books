from pydantic import BaseModel, ConfigDict


class Record(BaseModel):
    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid"
    )


class Month(Record):
    cases: int
    saved_seconds: int
    rupees_per_hour: int
    cost: int


def net(m: Month, usable_percent: int) -> int:
    if not 0 <= usable_percent <= 100:
        raise ValueError("bad percentage")
    value = m.cases * m.saved_seconds * m.rupees_per_hour
    return value * usable_percent // 360000 - m.cost


def main() -> None:
    m = Month(
        cases=2400,
        saved_seconds=90,
        rupees_per_hour=600,
        cost=12000,
    )
    for pct in [25, 50, 75]:
        print(pct, net(m, pct))


if __name__ == "__main__":
    main()
