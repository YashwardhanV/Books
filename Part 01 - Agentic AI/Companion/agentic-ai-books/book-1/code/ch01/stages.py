from dis import get_instructions


def twice(n: int) -> int:
    return n + n


def main() -> None:
    print(type(twice).__name__)
    steps = get_instructions(twice)
    for step in steps:
        if step.opname == "BINARY_OP":
            print(step.argrepr)
    print(twice(6))


if __name__ == "__main__":
    main()
