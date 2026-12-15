import re
from collections.abc import Iterator


def windows(
    text: str, size: int, overlap: int
) -> Iterator[tuple[int, int, str]]:
    if not 0 <= overlap < size:
        raise ValueError("expected 0 <= overlap < size")
    words = list(re.finditer(r"\S+", text))
    for i in range(0, len(words), size - overlap):
        stop = min(i + size, len(words))
        a, b = words[i].start(), words[stop - 1].end()
        yield a, b, text[a:b]
        if stop == len(words):
            break


if __name__ == "__main__":
    for row in windows("one two three four five six seven", 4, 1):
        print(row)
