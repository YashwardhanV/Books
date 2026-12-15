from collections.abc import Callable

from slip import label


def plain(topic: str) -> str:
    return topic.strip()


class FakeModel:
    def __call__(
        self,
        topic: str,
    ) -> str:
        title = topic.strip()
        return f"  A guide to {title}  "


def preview(
    topic: str,
    write: Callable[[str], str],
) -> str:
    return label(write(topic))


def main() -> None:
    model = FakeModel()
    print(preview("Trees", plain))
    print(preview("Trees", model))


if __name__ == "__main__":
    main()
