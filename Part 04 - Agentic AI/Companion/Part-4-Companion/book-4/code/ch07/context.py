from pydantic import BaseModel


class Child(BaseModel):
    key: str
    parent: str
    start: int
    end: int


def prepare(
    item: Child, parents: dict[str, str], path: str
) -> tuple[str, str]:
    body = parents[item.parent]
    if not 0 <= item.start < item.end <= len(body):
        raise ValueError("bad span")
    quote = body[item.start : item.end]
    return f"{path}\n{quote}", quote


def expand(
    hits: list[Child], parents: dict[str, str], limit: int
) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for hit in hits:
        if hit.parent in seen:
            continue
        body = parents[hit.parent]
        _, quote = prepare(hit, parents, "")
        text = body if len(body) <= limit else quote
        if len(text) <= limit:
            result.append(text)
            limit -= len(text)
            seen.add(hit.parent)
    return result


if __name__ == "__main__":
    parents = {"r2": "For E_17 only. Stop. Restart manually."}
    one = Child(key="c1", parent="r2", start=15, end=20)
    two = Child(key="c2", parent="r2", start=21, end=38)
    print(prepare(one, parents, "Relay / E_17"))
    print(expand([one, two], parents, 50))
    print(expand([one], parents, 9))
