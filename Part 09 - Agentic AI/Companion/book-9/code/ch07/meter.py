from pydantic import BaseModel, ConfigDict, Field


class Run(BaseModel):
    model_config = ConfigDict(
        allow_inf_nan=False, strict=True
    )
    hours: float = Field(gt=0)
    hourly: float = Field(ge=0)
    inputs: int = Field(ge=0)
    outputs: int = Field(gt=0)
    accepted: int = Field(gt=0)


def fake() -> Run:
    return Run(
        hours=2.0,
        hourly=36.0,
        inputs=600000,
        outputs=120000,
        accepted=1500,
    )


def report(r: Run) -> None:
    cost = r.hours * r.hourly
    total = r.inputs + r.outputs
    blend = cost * 1e6 / total
    print(f"INR per million total {blend:.2f}")
    per_out = cost * 1e6 / r.outputs
    print(f"INR per million out {per_out:.2f}")
    print(
        f"INR per card {cost / r.accepted:.3f}"
    )


if __name__ == "__main__":
    report(fake())
