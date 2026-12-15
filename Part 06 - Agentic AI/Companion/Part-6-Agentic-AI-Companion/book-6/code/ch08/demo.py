from dataclasses import dataclass, field
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Proposal(BaseModel):
    model_config = ConfigDict(
        strict=True, extra="forbid", frozen=True
    )
    deck: Literal["practice"]
    cards: int = Field(ge=1, le=5)


@dataclass(frozen=True)
class Pending:
    owner: str
    proposal: Proposal
    expires: int


@dataclass
class Gate:
    waiting: dict[str, Pending] = field(default_factory=dict)
    used: set[str] = field(default_factory=set)
    saved: list[Proposal] = field(default_factory=list)

    def pause(self, key: str, item: Pending) -> None:
        if key in self.used or key in self.waiting:
            raise ValueError("duplicate key")
        self.waiting[key] = item

    def resume(
        self,
        key: str,
        actor: str,
        now: int,
        verdict: Literal["yes", "no"],
    ) -> str:
        item = self.waiting.get(key)
        if not item:
            return "closed"
        if actor != item.owner:
            return "forbidden"
        self.used.add(key)
        del self.waiting[key]
        if now >= item.expires:
            return "expired"
        if verdict != "yes":
            return "declined"
        self.saved.append(item.proposal)
        return "saved"


def fake_model() -> Proposal:
    return Proposal(deck="practice", cards=3)


def main() -> None:
    gate = Gate()
    gate.pause("r7", Pending("a", fake_model(), 20))
    print("waiting", len(gate.saved))
    for actor in ("b", "a", "a"):
        print(gate.resume("r7", actor, 12, "yes"))
    print("effects", len(gate.saved))


if __name__ == "__main__":
    main()
