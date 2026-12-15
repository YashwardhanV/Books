def label(title: str) -> str:
    return f"Read: {title.strip()}"


def main() -> None:
    print(label("Queues"))


if __name__ == "__main__":
    main()
