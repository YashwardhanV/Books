from typing import Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator,
)


class Receipt(BaseModel):
    model_config = ConfigDict(
        strict=True, extra="forbid"
    )
    vendor: str = Field(min_length=1)
    base_paise: int = Field(ge=0)
    tax_paise: int = Field(ge=0)
    total_paise: int = Field(ge=0)
    evidence: str = Field(min_length=1)

    @model_validator(mode="after")
    def balance(self) -> Self:
        if (
            self.base_paise + self.tax_paise
            != self.total_paise
        ):
            raise ValueError("amounts disagree")
        return self


def check(text: str, raw: str) -> Receipt:
    item = Receipt.model_validate_json(raw)
    rupees, paise = divmod(item.total_paise, 100)
    label = f"TOTAL INR {rupees}.{paise:02d}"
    if (
        label != item.evidence
        or label not in text.splitlines()
    ):
        raise ValueError("verify total manually")
    return item


if __name__ == "__main__":
    text = "Kite\nItems 100.00\nTax 5.25\n"
    text += "TOTAL INR 105.25"
    raw = (
        '{"vendor":"Kite","base_paise":10000,'
        '"tax_paise":525,'
        '"total_paise":10525,'
        '"evidence":"TOTAL INR 105.25"}'
    )
    print(check(text, raw).total_paise)
