from hashlib import sha256

from pydantic import BaseModel, ConfigDict, Field


class Passage(BaseModel):
    model_config = ConfigDict(frozen=True)
    location: str
    text: str = Field(min_length=1)

    def digest(self) -> str:
        return sha256(self.text.encode()).hexdigest()[
            :12
        ]


def verify(
    p: Passage, version: str, quote: str
) -> str:
    if p.digest() != version:
        return "stale"
    if not quote.strip() or quote not in p.text:
        return "missing"
    return "located"


if __name__ == "__main__":
    a = Passage(
        location="a2", text="Loan term: 14 days."
    )
    b = Passage(
        location="a2", text="Loan term: 21 days."
    )
    print(a.digest())
    for record in (a, b):
        print(verify(record, a.digest(), "14 days"))
