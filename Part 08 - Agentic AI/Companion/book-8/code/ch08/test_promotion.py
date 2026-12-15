from feedback import Vote, accept, fake_model, queue


def test_reviewed_example() -> None:
    db = queue()
    accept(db, Vote(event=8, consent=True, topic="voice"))
    accept(db, Vote(event=9, consent=False, topic="voice"))
    # A human reviewer supplies the synthetic expectation.
    reviewed = {8: "48 h"}
    checks = []
    for key, topic in db.execute(
        "SELECT id, topic FROM cases WHERE state='pending'"
    ):
        if key in reviewed and topic == "voice":
            checks.append(reviewed[key])
            with db:
                db.execute(
                    "UPDATE cases SET state='linked' WHERE id=?",
                    (key,),
                )
    assert checks == ["48 h"]
    assert fake_model(1) != checks[0]
    assert fake_model(2) == checks[0]
    assert db.execute(
        "SELECT id FROM cases WHERE state='pending'"
    ).fetchall() == [(9,)]
    db.close()
