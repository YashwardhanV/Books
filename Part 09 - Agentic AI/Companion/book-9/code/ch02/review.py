from typing import Any, TypedDict

from langgraph.checkpoint.memory import (
    InMemorySaver,
)
from langgraph.graph import (
    END,
    START,
    StateGraph,
)
from langgraph.types import Command, interrupt


class State(TypedDict, total=False):
    passage: str
    draft: str
    allowed: bool
    result: str


def fake(text: str) -> str:
    return (
        f"Voice lifetime? | {text}"
        if text
        else ""
    )


def draft(s: State) -> State:
    return {"draft": fake(s["passage"])}


def choose(s: State) -> str:
    return "review" if s["draft"] else "skip"


def review(s: State) -> State:
    reply = interrupt({"preview": s["draft"]})
    return {"allowed": reply is True}


def finish(s: State) -> State:
    return {
        "result": "ready"
        if s.get("allowed")
        else "held"
    }


def build() -> Any:
    g = StateGraph(State)
    g.add_node("draft_card", draft)
    g.add_node("review", review)
    g.add_node("finish", finish)
    g.add_edge(START, "draft_card")
    g.add_conditional_edges(
        "draft_card",
        choose,
        {"review": "review", "skip": "finish"},
    )
    g.add_edge("review", "finish")
    g.add_edge("finish", END)
    return g.compile(
        checkpointer=InMemorySaver()
    )


if __name__ == "__main__":
    graph = build()
    cfg = {
        "configurable": {"thread_id": "demo-17"}
    }
    start = {"passage": "48 hours [V2]"}
    for update in graph.stream(
        start, cfg, stream_mode="updates"
    ):
        print(next(iter(update)))
    done = graph.invoke(
        Command(resume=True), cfg
    )
    print(done["result"])
