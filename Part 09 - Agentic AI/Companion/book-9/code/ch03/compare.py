from typing import Any, TypedDict

from langgraph.graph import (
    END,
    START,
    StateGraph,
)
from pydantic import BaseModel, ConfigDict
from pydantic_ai import Agent
from pydantic_ai.models.test import TestModel


class Card(BaseModel):
    model_config = ConfigDict(extra="forbid")
    front: str
    back: str


def fake() -> dict[str, str]:
    return {
        "front": "Voice lifetime?",
        "back": "48 hours",
    }


def hand(text: str) -> Card:
    return Card.model_validate(fake())


class State(TypedDict, total=False):
    text: str
    card: Card


def node(s: State) -> State:
    return {"card": Card.model_validate(fake())}


def graph(text: str) -> Card:
    g = StateGraph(State)
    g.add_node("draft", node)
    g.add_edge(START, "draft")
    g.add_edge("draft", END)
    result: Any = g.compile().invoke(
        {"text": text}
    )
    return result["card"]


def light(text: str) -> Card:
    model = TestModel(custom_output_args=fake())
    agent = Agent(
        model, output_type=Card, retries=0
    )
    return agent.run_sync(text).output


if __name__ == "__main__":
    for run in (hand, graph, light):
        card = run(
            "Voice checkpoints last 48 hours."
        )
        print(run.__name__, card.back)
