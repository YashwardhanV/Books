from markdown_it import MarkdownIt
from pydantic import BaseModel


class Section(BaseModel):
    path: tuple[str, ...]
    start: int
    raw: str


def split(text: str) -> list[Section]:
    lines = text.splitlines(keepends=True)
    tokens = MarkdownIt().parse(text)
    stack: list[tuple[int, str]] = []
    output: list[Section] = []
    start = 0

    def emit(end: int) -> None:
        raw = "".join(lines[start:end])
        if raw.strip():
            output.append(
                Section(
                    path=tuple(t for _, t in stack),
                    start=start + 1,
                    raw=raw,
                )
            )

    for i, token in enumerate(tokens):
        if token.type != "heading_open" or token.level != 0:
            continue
        assert token.map is not None
        first, after = token.map
        emit(first)
        level = int(token.tag[1:])
        while stack and stack[-1][0] >= level:
            stack.pop()
        stack.append((level, tokens[i + 1].content))
        start = after
    emit(len(lines))
    return output


if __name__ == "__main__":
    sample = "# Relay\nIntro\n## Limits\n```py\n# note\n```\n"
    for part in split(sample):
        print(part.start, part.path, len(part.raw.splitlines()))
