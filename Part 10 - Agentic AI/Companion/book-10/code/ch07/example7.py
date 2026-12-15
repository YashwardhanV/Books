from pydantic import BaseModel, ConfigDict


class Record(BaseModel):
    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid"
    )


class Index(Record):
    docs: int
    chunks: int
    dimensions: int
    copies: int


def vector_gb(i: Index) -> float:
    if min(i.docs, i.chunks, i.dimensions, i.copies) < 1:
        raise ValueError("positive counts only")
    return i.docs * i.chunks * i.dimensions * 4 * i.copies / 1e9


def main() -> None:
    for copies in [1, 2]:
        i = Index(
            docs=10_000_000, chunks=8, dimensions=768, copies=copies
        )
        print(f"{vector_gb(i):.2f} GB")


if __name__ == "__main__":
    main()
