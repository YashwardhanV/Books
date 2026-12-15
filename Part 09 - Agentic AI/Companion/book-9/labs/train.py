"""Single-device, single-example teaching loop for Qwen2.5."""

import argparse
import json
import random
from pathlib import Path
from typing import Any

import torch
from peft import (
    LoraConfig,
    PeftModel,
    get_peft_model,
    prepare_model_for_kbit_training,
)
from torch.nn.functional import logsigmoid
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    BitsAndBytesConfig,
)

from records import Card, Row, read

MODEL = "Qwen/Qwen2.5-0.5B-Instruct"


def encode(
    tok: Any, row: Row, answer: Card
) -> tuple[list[int], list[int]]:
    msgs = [{"role": "user", "content": row.prompt()}]
    prefix = tok.apply_chat_template(
        msgs, tokenize=True, add_generation_prompt=True
    )
    full = tok.apply_chat_template(
        msgs
        + [
            {
                "role": "assistant",
                "content": answer.model_dump_json(),
            }
        ],
        tokenize=True,
        add_generation_prompt=False,
    )
    if (
        full[: len(prefix)] != prefix
        or len(full) <= len(prefix)
        or len(full) > 512
    ):
        raise ValueError(f"bad boundary or length at {row.key}")
    return full, [-100] * len(prefix) + full[len(prefix) :]


def score(
    model: Any, pair: tuple[list[int], list[int]]
) -> torch.Tensor:
    ids, labels = (
        torch.tensor([x], device=model.device) for x in pair
    )
    result = model(input_ids=ids, labels=labels, use_cache=False)
    return -result.loss.float() * (labels[:, 1:] != -100).sum()


def step(
    model: Any, tok: Any, row: Row, preference: bool
) -> torch.Tensor:
    yes = encode(tok, row, row.answer)
    if not preference:
        return -score(model, yes) / sum(
            t != -100 for t in yes[1][1:]
        )
    if row.rejected is None:
        raise ValueError("missing rejected card")
    no = encode(tok, row, row.rejected)
    with torch.no_grad(), model.disable_adapter():
        ref = score(model, yes) - score(model, no)
    gap = score(model, yes) - score(model, no)
    return -logsigmoid(0.1 * (gap - ref))


def attach(model: Any) -> Any:
    return get_peft_model(
        model,
        LoraConfig(
            task_type="CAUSAL_LM",
            r=8,
            lora_alpha=16,
            lora_dropout=0.0,
            bias="none",
            target_modules=["q_proj", "v_proj"],
        ),
    )


def generate(model: Any, tok: Any, row: Row) -> str:
    ids = tok.apply_chat_template(
        [{"role": "user", "content": row.prompt()}],
        tokenize=True,
        add_generation_prompt=True,
        return_tensors="pt",
    ).to(model.device)
    with torch.no_grad():
        reply = model.generate(
            input_ids=ids,
            attention_mask=torch.ones_like(ids),
            do_sample=False,
            max_new_tokens=96,
            pad_token_id=tok.eos_token_id,
        )
    return tok.decode(
        reply[0, len(ids[0]) :], skip_special_tokens=True
    ).strip()


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("data", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--four", action="store_true")
    p.add_argument("--revision", required=True)
    p.add_argument("--epochs", type=int, default=1)
    p.add_argument("--dpo", action="store_true")
    p.add_argument(
        "--evaluate",
        type=Path,
        help="adapter to evaluate on test only",
    )
    args = p.parse_args()
    if args.epochs < 1:
        p.error("epochs must be positive")
    rows = read(args.data)
    if not torch.cuda.is_available():
        p.error("choose a GPU runtime for this lab")
    random.seed(9)
    torch.manual_seed(9)
    args.out.mkdir(parents=True, exist_ok=False)
    dtype = (
        torch.bfloat16
        if torch.cuda.is_bf16_supported()
        else torch.float16
    )
    tok = AutoTokenizer.from_pretrained(
        MODEL, revision=args.revision
    )
    opts: dict[str, Any] = {}
    if args.four:
        opts["quantization_config"] = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_use_double_quant=True,
            bnb_4bit_compute_dtype=dtype,
        )
    base = AutoModelForCausalLM.from_pretrained(
        MODEL,
        revision=args.revision,
        dtype=dtype,
        device_map={"": 0},
        **opts,
    )
    if args.four:
        base = prepare_model_for_kbit_training(
            base, use_gradient_checkpointing=False
        )
    meta = {
        "model": MODEL,
        "revision": args.revision,
        "four": args.four,
        "dtype": str(dtype),
        "dpo": args.dpo,
        "epochs": args.epochs,
    }
    if args.evaluate:
        prior = json.loads((args.evaluate / "run.json").read_text())
        for k in ("model", "revision", "four", "dtype"):
            if prior[k] != meta[k]:
                p.error(f"mismatch in {k}")
        meta = prior
        model = PeftModel.from_pretrained(base, str(args.evaluate))
        split = "test"
    else:
        model = attach(base)
        model.print_trainable_parameters()
        optim = torch.optim.AdamW(
            [p for p in model.parameters() if p.requires_grad],
            lr=5e-6 if args.dpo else 1e-4,
        )
        train = [r for r in rows if r.split == "train"]
        model.train()
        for epoch in range(args.epochs):
            random.shuffle(train)
            for row in train:
                optim.zero_grad(set_to_none=True)
                loss = step(model, tok, row, args.dpo)
                loss.backward()
                torch.nn.utils.clip_grad_norm_(
                    model.parameters(), 1.0, error_if_nonfinite=True
                )
                optim.step()
                print(
                    epoch,
                    row.key,
                    round(loss.item(), 4),
                    flush=True,
                )
        model.save_pretrained(str(args.out))
        tok.save_pretrained(str(args.out))
        split = "dev"
    (args.out / "run.json").write_text(json.dumps(meta, indent=2))
    model.eval()
    with (args.out / f"{split}.jsonl").open(
        "w", encoding="utf8"
    ) as f:
        for row in rows:
            if row.split != split:
                continue
            with model.disable_adapter():
                first = generate(model, tok, row)
            second = generate(model, tok, row)
            print(
                json.dumps(
                    {"key": row.key, "base": first, "trial": second}
                ),
                file=f,
            )
    print(
        "peak allocated MiB",
        round(torch.cuda.max_memory_allocated() / 2**20),
    )


if __name__ == "__main__":
    main()
