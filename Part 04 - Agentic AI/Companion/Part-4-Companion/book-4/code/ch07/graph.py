from typing import NamedTuple


class Edge(NamedTuple):
    src: str
    relation: str
    dst: str
    passage: str


def paths(
    start: str, edges: list[Edge], visible: set[str]
) -> list[tuple[str, str, str]]:
    allowed = [e for e in edges if e.passage in visible]
    return [
        (b.dst, a.passage, b.passage)
        for a in allowed
        if a.src == start and a.relation == "uses"
        for b in allowed
        if b.src == a.dst and b.relation == "defined_in"
    ]


if __name__ == "__main__":
    edges = [
        Edge("Relay", "uses", "budget", "p1"),
        Edge("budget", "defined_in", "Atlas 4", "p2"),
        Edge("budget", "mentions", "Notes 2", "p3"),
    ]
    print(paths("Relay", edges, {"p1", "p2", "p3"}))
    print(paths("Relay", edges, {"p1", "p3"}))
