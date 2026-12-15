import sys
from typing import Protocol


class Speech(Protocol):
    def transcribe(
        self, audio: str, *, fp16: bool
    ) -> dict: ...


def transcript(model: Speech, path: str) -> str:
    result = model.transcribe(path, fp16=False)
    text = result["text"].strip()
    if not text:
        raise ValueError("no transcript")
    return text


if __name__ == "__main__":
    import whisper

    print(
        transcript(
            whisper.load_model("base"), sys.argv[1]
        )
    )
