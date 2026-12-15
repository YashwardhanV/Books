valid = ('{"page":1}', '{"page":2}', '{"page":10}')


def allowed(prefix: str, candidates: list[str]) -> list[str]:
    return [
        piece
        for piece in candidates
        if any(s.startswith(prefix + piece) for s in valid)
    ]


prefix = '{"page":'
for tail in ("", "1", "10", "10}"):
    s = prefix + tail
    print(
        tail or "start", allowed(s, ["1", "0}", "2}", "}", "9"])
    )
    print("may stop", s in valid)
