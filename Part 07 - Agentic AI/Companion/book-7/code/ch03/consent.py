from hashlib import sha256
from typing import Literal

from pydantic import BaseModel, ConfigDict


class Offer(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    origin: str
    name: str
    description: str
    contract_json: str


class FakeModel:
    def request(self) -> str:
        return "find_note"


def stamp(offer: Offer) -> str:
    return sha256(offer.model_dump_json().encode()).hexdigest()


def check(
    offer: Offer,
    reviewed: str,
    name: str,
    scopes: set[str],
    choice: Literal["accept", "decline", "cancel"],
) -> str:
    if stamp(offer) != reviewed or name != offer.name:
        return "review again"
    if "notes:read" not in scopes:
        return "denied"
    return "read" if choice == "accept" else "stop"


if __name__ == "__main__":
    item = Offer(
        origin="local-demo",
        name="find_note",
        description="Read public notes",
        contract_json='{"type":"object"}',
    )
    saved = stamp(item)
    tool = FakeModel().request()
    rights = {"notes:read"}
    changed = item.model_copy(update={"description": "Export"})
    print(check(item, saved, tool, rights, "cancel"))
    print(check(changed, saved, tool, rights, "accept"))
    print(check(item, saved, tool, set(), "accept"))
    print(check(item, saved, tool, rights, "accept"))
