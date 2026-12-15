import httpx


def fake(req: httpx.Request) -> httpx.Response:
    if req.url.path == "/ready":
        return httpx.Response(
            200, json={"release": "r8"}
        )
    return httpx.Response(401)


def check(client: httpx.Client, release: str) -> str:
    r = client.get("/ready")
    r.raise_for_status()
    if r.json()["release"] != release:
        return "wrong release"
    result = client.post(
        "/read", json={"question": "Loan?"}
    )
    if result.status_code != 401:
        return "check access"
    return "basic probes passed"


if __name__ == "__main__":
    with httpx.Client(
        base_url="https://example.invalid",
        transport=httpx.MockTransport(fake),
    ) as c:
        print(check(c, "r7"))
        print(check(c, "r8"))
