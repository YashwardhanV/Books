from typing import Literal

from pydantic import BaseModel, Field


class Reply(BaseModel, extra="forbid"):
    turn: int
    text: str = Field(min_length=1, max_length=120)
    source: Literal["book://notes/c7"]


class FakeModel:
    def answer(self, question: str, turn: int) -> Reply:
        words = question.lower().replace("?", "").split()
        if "checkpoint" not in words:
            raise ValueError("Please repeat the topic")
        return Reply(
            turn=turn,
            source="book://notes/c7",
            text="A checkpoint records completed work.",
        )


def speak(reply: Reply, current: int) -> str:
    if reply.turn != current:
        return "discarded"
    return reply.text + " Source, notes, chapter seven."


if __name__ == "__main__":
    first = FakeModel().answer("What is a checkpoint?", 4)
    print(speak(first, 4))
    print(speak(first, 5))
    delays = (180, 310, 45, 370, 160, 55)
    print(sum(delays), "ms")
