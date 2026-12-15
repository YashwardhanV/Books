import subprocess
import wave
from pathlib import Path
from unittest.mock import Mock

import pytest
import voice


@pytest.mark.parametrize("rate", [16000, 8000])
def test_wav(
    rate: int, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    audio = tmp_path / "test.wav"
    with wave.open(str(audio), "wb") as f:
        f.setparams((1, 2, rate, 0, "NONE", "none"))
        f.writeframes(bytes(rate * 2))
    monkeypatch.setenv("WHISPER_MODEL", "fixture")
    speech = Mock(
        return_value=subprocess.CompletedProcess(
            [], 0, stdout="What is a checkpoint?"
        )
    )
    monkeypatch.setattr(subprocess, "run", speech)
    if rate == 8000:
        with pytest.raises(ValueError):
            voice.main(audio)
        speech.assert_not_called()
    else:
        voice.main(audio)
        assert speech.call_count == 2
        assert speech.call_args.kwargs["input"].startswith(
            "A checkpoint"
        )
