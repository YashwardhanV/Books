from typing import Literal

from pydantic import BaseModel, ConfigDict


class Plan(BaseModel):
    model_config = ConfigDict(extra="forbid")
    method: Literal["tools/list", "resources/list"]


class FakeModel:
    def plan(self) -> Plan:
        return Plan(method="tools/list")


def dispatch(
    events: list[str], features: set[str], plan: Plan
) -> str:
    if events != ["initialize", "result", "initialized"]:
        return "wait"
    if plan.method.split("/")[0] not in features:
        return "unavailable"
    return plan.method


if __name__ == "__main__":
    history = ["initialize", "result"]
    proposal = FakeModel().plan()
    print(dispatch(history, {"tools"}, proposal))
    history.append("initialized")
    print(dispatch(history, {"resources"}, proposal))
    print(dispatch(history, {"tools"}, proposal))
