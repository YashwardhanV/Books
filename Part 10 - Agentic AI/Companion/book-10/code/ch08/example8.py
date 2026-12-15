from pydantic import BaseModel, ConfigDict


class Record(BaseModel):
    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid"
    )


class Claim(Record):
    name: str
    required: frozenset[str]


def gaps(claims: list[Claim], files: set[str]) -> list[str]:
    return [
        f"{c.name} needs {item}"
        for c in claims
        for item in sorted(c.required - files)
    ]


def main() -> None:
    proof = frozenset({"cases.csv", "report.md"})
    claim = Claim(name="evaluation", required=proof)
    print(gaps([claim], {"report.md"}))
    print(gaps([claim], set(proof)))


if __name__ == "__main__":
    main()
