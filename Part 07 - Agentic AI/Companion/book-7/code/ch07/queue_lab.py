from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import uuid4

from checkpoint import process
from redis import Redis


def demo(r: Redis) -> None:
    stream = "demo:" + uuid4().hex
    group = "notes"
    with TemporaryDirectory() as tmp:
        db = Path(tmp) / "work.db"
        r.xgroup_create(stream, group, id="0", mkstream=True)
        try:
            r.xadd(stream, {"job": "J7"})
            batch = r.xreadgroup(
                group, "first", {stream: ">"}, count=1
            )
            mid, data = batch[0][1][0]
            try:
                process(db, data["job"], crash=True)
            except InterruptedError:
                print(
                    "pending", r.xpending(stream, group)["pending"]
                )
            claimed = r.xautoclaim(
                stream, group, "second", 0, "0-0"
            )
            new_id, fields = claimed[1][0]
            if new_id != mid:
                raise ValueError("Wrong delivery")
            print(process(db, fields["job"]))
            print("ack", r.xack(stream, group, new_id))
        finally:
            r.delete(stream)


if __name__ == "__main__":
    with Redis(
        host="127.0.0.1",
        port=6379,
        decode_responses=True,
        socket_timeout=3,
    ) as conn:
        demo(conn)
