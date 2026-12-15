import asyncio

from engine import Call, Decision, Memory, resume, run


async def fake_model(history: tuple[str, ...]) -> Decision:
    match len(history):
        case 3:
            return Call("report", '{"metric":"minutes"}')
        case 4:
            return Call(
                "report", '{"metric":"minutes","first_day":1}'
            )
        case _:
            return Call("keep", '{"label":"review"}')


async def main() -> None:
    mem = Memory(style={"a": "brief"})
    question = "Show total minutes by topic. Keep for review."
    s = await run("a", question, fake_model, mem)
    print(*s.trace, sep=" / ")
    print(s.report)
    if s.pending:
        print("proposed label", s.pending.label)
        now = asyncio.get_running_loop().time()
        for vote in ("yes", "yes"):
            print(resume(s, mem, "a", vote, now))
    print("stored", len(mem.saved))
    print("last metric", mem.last.get("a"))


if __name__ == "__main__":
    asyncio.run(main())
