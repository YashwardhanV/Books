from dataclasses import dataclass, field
from typing import Literal

from pydantic import BaseModel, ConfigDict


class Preference(BaseModel):
    model_config = ConfigDict(
        extra="forbid", strict=True, frozen=True
    )
    format: Literal["short", "detailed"]


def fake_model(message: str) -> Preference | None:
    if message == "Remember: short answers.":
        return Preference(format="short")
    return None


@dataclass(frozen=True)
class Episode:
    chapter: int
    day: int


@dataclass
class Store:
    facts: dict[str, Preference] = field(default_factory=dict)
    log: dict[str, list[Episode]] = field(default_factory=dict)

    def remember(
        self, user: str, message: str, consent: bool
    ) -> None:
        fact = fake_model(message)
        if consent and fact:
            self.facts[user] = fact

    def context(self, user: str, day: int) -> str:
        recent = [
            e
            for e in self.log.get(user, [])
            if 0 <= day - e.day < 7
        ]
        self.log[user] = recent
        fact = self.facts.get(user)
        style = fact.format if fact else "default"
        return f"{style} {[e.chapter for e in recent[-2:]]}"

    def forget(self, user: str) -> None:
        self.facts.pop(user, None)
        self.log.pop(user, None)


def main() -> None:
    store = Store()
    working = ["compare plans"]
    store.remember("u", "Remember: short answers.", True)
    store.log["u"] = [Episode(2, 1), Episode(5, 6)]
    print(working[0], store.context("u", 7))
    working.clear()
    print(working, store.context("u", 8))
    print(store.context("v", 8))
    store.forget("u")
    print(store.context("u", 8))


if __name__ == "__main__":
    main()
