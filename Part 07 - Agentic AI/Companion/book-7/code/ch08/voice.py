import os
import subprocess
import sys
import wave
from pathlib import Path
from time import perf_counter

from dotenv import load_dotenv
from turn import FakeModel, speak


def transcribe(file: Path) -> str:
    with wave.open(str(file), "rb") as audio:
        if (
            audio.getframerate(),
            audio.getnchannels(),
            audio.getsampwidth(),
        ) != (16000, 1, 2):
            raise ValueError("Use 16 kHz mono PCM16")
        if not 1 <= audio.getnframes() <= 16000 * 15:
            raise ValueError("Use a short recording")
    result = subprocess.run(
        [
            "whisper-cli",
            "-m",
            os.environ["WHISPER_MODEL"],
            "-f",
            str(file.resolve()),
            "-nt",
            "-np",
            "-l",
            "en",
        ],
        capture_output=True,
        text=True,
        check=True,
        timeout=45,
    )
    return result.stdout.strip()


def play(text: str) -> None:
    subprocess.run(
        ["espeak-ng", "--stdin"],
        input=text,
        text=True,
        check=True,
        timeout=30,
    )


def main(file: Path) -> None:
    load_dotenv()
    start = perf_counter()
    question = transcribe(file)
    heard = perf_counter()
    answer = FakeModel().answer(question, 1)
    ready = perf_counter()
    print(answer.source)
    play(speak(answer, 1))
    end = perf_counter()
    for key, seconds in [
        ("recognition", heard - start),
        ("answer", ready - heard),
        ("playback including speech", end - ready),
    ]:
        print(key, round(seconds * 1000), "ms")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
