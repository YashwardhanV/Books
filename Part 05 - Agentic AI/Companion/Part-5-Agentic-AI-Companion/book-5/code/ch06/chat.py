import os
from collections.abc import Iterator
from contextlib import closing
from uuid import uuid4

import streamlit as st
from votes import connect, vote


def fake(question: str) -> Iterator[str]:
    if question.strip().casefold() == "atlas loan?":
        yield "14 "
        yield "days."
    else:
        yield "No evidence."


def controls(turn: str, answer: str) -> None:
    if answer == "14 days.":
        st.caption("a2 · Atlas handbook · Loan term")
    value = st.feedback("thumbs", key="vote-" + turn)
    if value is not None:
        path = os.getenv("VOTE_DB", "votes.sqlite")
        with closing(connect(path)) as db:
            vote(db, "demo", turn, value)
        st.caption("Feedback saved")


st.title("Reading room")
history = st.session_state.setdefault("turns", [])
for turn, q, answer in history:
    st.chat_message("user").text(q)
    with st.chat_message("assistant"):
        st.write(answer)
        controls(turn, answer)

if q := st.chat_input(
    "Try Atlas loan?", max_chars=200
):
    st.chat_message("user").text(q)
    with st.chat_message("assistant"):
        answer = str(st.write_stream(fake(q)))
        turn = uuid4().hex
        history.append((turn, q, answer))
        controls(turn, answer)
