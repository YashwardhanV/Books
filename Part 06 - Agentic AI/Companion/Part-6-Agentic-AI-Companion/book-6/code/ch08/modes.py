from typing import Literal

type Mode = Literal["ask", "allow-list", "auto"]


def policy(
    mode: Mode,
    operation: str,
    permitted: set[str],
    preapproved: set[str],
) -> str:
    if operation not in permitted:
        return "deny"
    if operation == "export":
        return "pause"
    if operation not in {"find", "open"}:
        return "deny"
    if mode == "auto":
        return "run"
    if mode == "allow-list" and operation in preapproved:
        return "run"
    if mode in {"allow-list", "ask"}:
        return "pause"
    return "deny"


def fake_model() -> list[str]:
    return ["find", "open", "export", "remove"]


def main() -> None:
    allowed = {"find", "open", "export"}
    modes: list[Mode] = ["ask", "allow-list", "auto"]
    for mode in modes:
        print(
            mode,
            *(
                policy(mode, name, allowed, {"find"})
                for name in fake_model()
            ),
        )


if __name__ == "__main__":
    main()
