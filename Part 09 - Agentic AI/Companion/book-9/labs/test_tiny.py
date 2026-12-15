from pathlib import Path
from typing import Any

import pytest

torch = pytest.importorskip("torch")
pytest.importorskip("peft")


class Tokens:
    def apply_chat_template(
        self, msgs: list[dict[str, str]], **kw: Any
    ) -> list[int]:
        if len(msgs) == 1:
            return [1, 2, 3]
        return [
            1,
            2,
            3,
            4 if "voice checkpoint" in msgs[-1]["content"] else 5,
            6,
        ]


@pytest.mark.parametrize("dpo", [True, False])
def test_gradient(dpo: bool, tmp_path: Path) -> None:
    from transformers import Qwen2Config, Qwen2ForCausalLM
    from peft import PeftModel
    from train import attach, read, step, score, encode

    torch.manual_seed(123)
    torch.set_num_threads(1)
    base = Qwen2ForCausalLM(
        Qwen2Config(
            vocab_size=16,
            hidden_size=16,
            intermediate_size=32,
            num_attention_heads=2,
            num_key_value_heads=1,
            num_hidden_layers=1,
        )
    )
    from copy import deepcopy

    plain = deepcopy(base)
    model = attach(base)
    row = read(Path(__file__).with_name("cards.jsonl"))[0]
    pair = encode(Tokens(), row, row.answer)
    with torch.no_grad(), model.disable_adapter():
        old = score(model, pair)
    opt = torch.optim.AdamW(
        [p for p in model.parameters() if p.requires_grad], lr=0.01
    )
    loss = step(model, Tokens(), row, dpo)
    loss.backward()
    assert any(
        p.grad is not None and p.grad.abs().sum() > 0
        for p in model.parameters()
    )
    opt.step()
    with torch.no_grad(), model.disable_adapter():
        assert torch.allclose(old, score(model, pair))
    model.save_pretrained(tmp_path, save_embedding_layers=False)
    restored = PeftModel.from_pretrained(plain, tmp_path)
    assert step(restored, Tokens(), row, dpo).item() < loss.item()
