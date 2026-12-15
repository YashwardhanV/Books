import os
import re
import subprocess
from uuid import uuid4

from analyse import FakeModel, Proposal, program
from dotenv import load_dotenv


def command(image: str, name: str) -> list[str]:
    if not re.fullmatch(r"python@sha256:[a-f0-9]{64}", image):
        raise ValueError("Use a reviewed Python image digest")
    return [
        "docker",
        "run",
        "--rm",
        "--pull=never",
        "--name",
        name,
        "--network=none",
        "--read-only",
        "--user=65534:65534",
        "--cap-drop=ALL",
        "--security-opt=no-new-privileges",
        "--pids-limit=16",
        "--memory=64m",
        "--memory-swap=64m",
        "--cpus=0.5",
        "--log-driver=none",
        "-i",
        image,
        "python",
        "-I",
        "-B",
        "-S",
        "-",
    ]


def run(p: Proposal) -> int:
    source = program(p)
    name = "reading-" + uuid4().hex
    args = command(os.environ["LAB_IMAGE"], name)
    try:
        job = subprocess.run(
            args,
            input=source,
            text=True,
            timeout=8,
            stdout=subprocess.PIPE,
            check=True,
        )
    except subprocess.TimeoutExpired:
        subprocess.run(
            ["docker", "rm", "-f", name], check=True, timeout=5
        )
        raise
    if not re.fullmatch(r"[0-9]{1,7}\n", job.stdout):
        raise ValueError("Bad report")
    return int(job.stdout)


if __name__ == "__main__":
    load_dotenv()
    print(run(FakeModel().write()))
