from dataclasses import dataclass, field

from pydantic import BaseModel, ConfigDict, Field, ValidationError


class Save(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    chapter: int = Field(ge=1, le=9)
    count: int = Field(ge=1, le=5)


@dataclass
class Ledger:
    entries: dict[tuple[str, str], tuple[Save, str]] = field(
        default_factory=dict
    )

    def submit(self, owner: str, key: str, raw: str) -> str:
        try:
            job = Save.model_validate_json(raw)
        except ValidationError:
            return "INVALID: chapter 1..9, count 1..5"
        scope = (owner, key)
        if scope in self.entries:
            old, receipt = self.entries[scope]
            if old != job:
                return "CONFLICT: check original request"
            return receipt
        receipt = f"batch-{len(self.entries) + 1}"
        self.entries[scope] = (job, receipt)
        return receipt


def choose(allowed: set[str], goal: str) -> list[str]:
    tags = {
        "browse": {"read", "find"},
        "prepare": {"read", "draft"},
        "commit": {"save"},
    }
    return sorted(allowed & tags.get(goal, set()))


def fake_model() -> list[str]:
    good = '{"chapter":2,"count":3}'
    return [
        '{"chapter":2,"count":9}',
        good,
        good,
        '{"chapter":2,"count":4}',
    ]


def main() -> None:
    print(choose({"read", "find", "save"}, "browse"))
    ledger = Ledger()
    for body in fake_model():
        print(ledger.submit("ada", "intent-8", body))
    print(len(ledger.entries), "batch stored")


if __name__ == "__main__":
    main()
