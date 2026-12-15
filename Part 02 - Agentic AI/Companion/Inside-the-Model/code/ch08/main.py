def cache(
    layers: int,
    heads: int,
    width: int,
    tokens: int,
    streams: int = 1,
    element: int = 2,
) -> int:
    return (
        2 * layers * heads * width * tokens * streams * element
    )


def seconds(prompt: int, output: int) -> float:
    if prompt < 1 or output < 1:
        raise ValueError("positive counts required")
    return 0.08 + prompt / 1000 + (output - 1) / 20


for h in (8, 32):
    for n in (1, 4):
        size = cache(32, h, 128, 4096, n)
        print(h, n, size // 2**20, "MiB")
for a, b in [(1000, 101), (500, 101), (1000, 51)]:
    print(a, b, round(seconds(a, b), 2), "s")
