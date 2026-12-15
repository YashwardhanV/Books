from pathlib import Path
from tempfile import TemporaryDirectory


class FakeModel:
    def suggestions(self) -> list[str]:
        return ["index.txt", "../outside.txt"]


with TemporaryDirectory() as folder:
    root = Path(folder).resolve()
    for name in FakeModel().suggestions():
        target = (root / name).resolve()
        print(name, target.is_relative_to(root))
