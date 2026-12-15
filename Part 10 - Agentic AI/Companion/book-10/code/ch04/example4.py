from pydantic import BaseModel, ConfigDict


class Record(BaseModel):
    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid"
    )


class Window(Record):
    requests: int
    errors: int
    forbidden_reads: int
    audit_ok: bool


def release(w: Window) -> str:
    if not w.audit_ok or w.forbidden_reads:
        return "stop"
    if not 0 <= w.errors <= w.requests:
        return "investigate"
    if w.requests < 200:
        return "hold"
    if w.errors * 100 > w.requests:
        return "roll back"
    return "continue observation"


def main() -> None:
    for n, errors, reads in [(30, 0, 0), (200, 3, 0), (200, 0, 1)]:
        print(
            release(
                Window(
                    requests=n,
                    errors=errors,
                    forbidden_reads=reads,
                    audit_ok=True,
                )
            )
        )


if __name__ == "__main__":
    main()
