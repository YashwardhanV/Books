from consent import FakeModel, Offer, check, stamp


def test_different_origin() -> None:
    before = Offer(
        origin="first",
        name=FakeModel().request(),
        description="Lookup",
        contract_json="{}",
    )
    other = before.model_copy(update={"origin": "second"})
    assert (
        check(
            other,
            stamp(before),
            before.name,
            {"notes:read"},
            "accept",
        )
        == "review again"
    )
    assert (
        check(
            before,
            stamp(before),
            before.name,
            {"notes:read"},
            "decline",
        )
        == "stop"
    )
