from typing import NamedTuple


class View(NamedTuple):
    version: int
    matches: int
    title: str


class FakeModel:
    def choose(self, view: View) -> tuple[int, str]:
        return view.version, view.title


def permit(plan: tuple[int, str], view: View) -> str:
    if plan != (view.version, view.title):
        return "observe again"
    if view.matches != 1:
        return "ask for a unique edition"
    return "open"


a = View(4, 1, "Queues")
proposal = FakeModel().choose(a)
print(permit(proposal, View(5, 1, "Queues")))
print(permit(proposal, View(4, 2, "Queues")))
print(permit(proposal, a))
