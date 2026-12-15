import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

from local import call
from records import read


def propose(data: Path, out: Path) -> None:
    load_dotenv()
    url = os.getenv("BASE_URL", "http://127.0.0.1:11434/v1")
    model = os.environ["LOCAL_MODEL"]
    rows = read(data)
    with out.open("x", encoding="utf8") as file:
        for row in rows:
            if row.split == "train":
                result = call(url, model, row.prompt())
                print(
                    json.dumps(
                        {
                            "key": row.key,
                            "teacher": model,
                            "review": "pending",
                            "result": result,
                        }
                    ),
                    file=file,
                    flush=True,
                )


if __name__ == "__main__":
    propose(Path(sys.argv[1]), Path(sys.argv[2]))
