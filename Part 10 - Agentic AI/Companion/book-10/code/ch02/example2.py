from pydantic import BaseModel, ConfigDict


class Record(BaseModel):
    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid"
    )


class Reader(Record):
    org: str
    groups: frozenset[str]


class Page(Record):
    org: str
    group: str
    key: str


class FakeModel:
    def __init__(self) -> None:
        self.seen: list[str] = []

    def choose(self, keys: list[str]) -> str:
        self.seen.extend(keys)
        return keys[0]


def route(
    user: Reader,
    pages: list[Page],
    model: FakeModel,
    audit: list[str],
) -> str:
    keys = [
        p.key
        for p in pages
        if p.org == user.org and p.group in user.groups
    ]
    result = model.choose(keys) if keys else "refer"
    if result not in keys:
        result = "refer"
    audit.append("refer" if result == "refer" else "read")
    return result


def main() -> None:
    pages = [
        Page(org="A", group="desk", key="R4"),
        Page(org="B", group="desk", key="X1"),
    ]
    model = FakeModel()
    events: list[str] = []
    for groups in (frozenset({"desk"}), frozenset()):
        print(
            route(
                Reader(org="A", groups=groups), pages, model, events
            )
        )
    print(model.seen, events)


if __name__ == "__main__":
    main()
