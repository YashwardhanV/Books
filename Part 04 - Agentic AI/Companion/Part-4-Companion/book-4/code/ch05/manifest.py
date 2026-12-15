import json
from hashlib import sha256


def digest(*fields: str) -> str:
    encoded = json.dumps(fields, ensure_ascii=False).encode()
    return sha256(encoded).hexdigest()


def compare(
    old: dict[str, str], new: dict[str, str]
) -> tuple[list[str], list[str], int]:
    changed = sorted(k for k in new if new[k] != old.get(k))
    removed = sorted(old.keys() - new.keys())
    needed = set(new.values()) - set(old.values())
    return changed, removed, len(needed)


if __name__ == "__main__":
    a = digest("encoder-1", "Keep turns whole")
    b = digest("encoder-1", "Use five turns")
    c = digest("encoder-1", "Budget by tokens")
    old = {"intro": a, "rule": b, "appendix": a}
    new = {"intro": a, "rule": c, "review": a}
    print(compare(old, new))
    print(compare(new, new))
