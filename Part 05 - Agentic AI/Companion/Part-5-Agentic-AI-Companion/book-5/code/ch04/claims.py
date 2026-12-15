from typing import NamedTuple


class Claim(NamedTuple):
    supported: bool
    relevant: bool
    links: tuple[bool, ...]


if __name__ == "__main__":
    rows = [
        Claim(True, True, (True,)),
        Claim(True, False, (False,)),
        Claim(False, True, ()),
    ]
    links = [ok for row in rows for ok in row.links]
    print(
        "faithful",
        sum(r.supported for r in rows),
        "/",
        len(rows),
    )
    print(
        "relevant",
        sum(r.relevant for r in rows),
        "/",
        len(rows),
    )
    print(
        "correct links", sum(links), "/", len(links)
    )
    print(
        "covered",
        sum(any(r.links) for r in rows),
        "/",
        len(rows),
    )
