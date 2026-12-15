from writers import FakeModel, preview


def test_title() -> None:
    model = FakeModel()
    actual = preview("Trees", model)
    expected = "Read: A guide to Trees"
    assert actual == expected
