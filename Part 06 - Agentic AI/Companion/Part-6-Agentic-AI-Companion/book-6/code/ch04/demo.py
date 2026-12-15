import asyncio
from dataclasses import dataclass


@dataclass(frozen=True)
class Draft:
    text: str
    source: str


def fake_model(topic: str, feedback: str) -> Draft:
    snippets = {
        "loop": "Bound the steps.",
        "plan": "Check the goal.",
    }
    ids = {"loop": "C2", "plan": "C5"}
    return Draft(snippets[topic], ids[topic] if feedback else "")


async def worker(topic: str) -> Draft:
    feedback = ""
    expected = {"loop": "C2", "plan": "C5"}[topic]
    for _ in range(2):
        await asyncio.sleep(0)
        draft = fake_model(topic, feedback)
        if draft.source == expected:
            return draft
        feedback = "Attach the supplied chapter ID."
    raise ValueError("missing evidence")


def route(question: str) -> str:
    return "compare" if " versus " in question else "single"


async def workflow(question: str) -> list[str]:
    cleaned = question.strip().lower()
    kind = route(cleaned)
    parts = cleaned.split(" versus ")
    if len(parts) > 2 or set(parts) - {"loop", "plan"}:
        return ["clarify"]
    print(kind, len(parts))
    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(worker(p)) for p in parts]
    results = [task.result() for task in tasks]
    return [f"{d.text} [{d.source}]" for d in results]


async def main() -> None:
    for question in ("Loop", "loop versus plan", "new"):
        print(*await workflow(question), sep="\n")


if __name__ == "__main__":
    asyncio.run(main())
