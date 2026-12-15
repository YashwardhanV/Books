import itertools
from collections import Counter

type Pair = tuple[int, int]


def replace(xs: list[int], pair: Pair, new: int) -> list[int]:
    out: list[int] = []
    i = 0
    while i < len(xs):
        if tuple(xs[i : i + 2]) == pair:
            out.append(new)
            i += 2
        else:
            out.append(xs[i])
            i += 1
    return out


def learn(text: str, limit: int) -> list[Pair]:
    xs = list(text.encode())
    rules: list[Pair] = []
    for _ in range(limit):
        counts = Counter(itertools.pairwise(xs))
        if not counts:
            break
        pair = min(counts, key=lambda p: (-counts[p], p))
        if counts[pair] < 2:
            break
        xs = replace(xs, pair, 256 + len(rules))
        rules.append(pair)
    return rules


def encode(text: str, rules: list[Pair]) -> list[int]:
    xs = list(text.encode())
    for new, pair in enumerate(rules, 256):
        xs = replace(xs, pair, new)
    return xs


def pieces(rules: list[Pair]) -> list[bytes]:
    table = [bytes([i]) for i in range(256)]
    for a, b in rules:
        table.append(table[a] + table[b])
    return table


def decode(ids: list[int], rules: list[Pair]) -> str:
    table = pieces(rules)
    return b"".join(table[i] for i in ids).decode()


if __name__ == "__main__":
    rules = learn("banana banana", 3)
    print(rules)
    ids = encode("banana", rules)
    print(ids, decode(ids, rules))
    msg = "फ़ाइल 42"
    print(decode(encode(msg, rules), rules) == msg)
