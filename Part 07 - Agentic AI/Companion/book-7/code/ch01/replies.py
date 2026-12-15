import json


class FakeModel:
    def requests(self) -> dict[int, str]:
        return {10: "index", 11: "chapter"}


pending = FakeModel().requests()
for number in [11, 10, 11]:
    line = json.dumps(
        {"jsonrpc": "2.0", "id": number, "result": {"contents": []}}
    )
    reply = json.loads(line)
    print(reply["id"], pending.pop(reply["id"], "late"))
