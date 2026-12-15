import json
import os

from dotenv import load_dotenv
from fastapi import FastAPI, Response
from fastapi.testclient import TestClient

app = FastAPI()
ready = {"db": True, "model": False}


@app.get("/live")
def live() -> dict[str, bool]:
    return {"alive": True}


@app.get("/ready")
def probe(response: Response) -> dict[str, bool]:
    ok = all(ready.values())
    response.status_code = 200 if ok else 503
    print(
        json.dumps(
            dict(
                event="readiness",
                release=os.getenv(
                    "LAB_RELEASE", "dev"
                ),
                status=response.status_code,
            )
        )
    )
    return {"ready": ok}


if __name__ == "__main__":
    load_dotenv()
    with TestClient(app) as c:
        print(c.get("/live").json())
        c.get("/ready")
        ready["model"] = True
        c.get("/ready")
