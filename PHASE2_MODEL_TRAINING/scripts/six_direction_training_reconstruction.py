#!/usr/bin/env python3
"""
BIKOLBRIDGE — SIX-DIRECTION NLLB + LoRA TRAINING PIPELINE

REPRODUCIBILITY NOTE:
This is a reconstructed, self-contained pipeline based on the six-direction
dataset/tokenizer/LoRA cells in the archived Phase_2.ipynb. It is NOT claimed
to be the exact original final training-run script. The historical notebook
does not contain a complete authoritative final run script/log.

It deliberately writes to a NEW output directory and refuses to overwrite it.
It does not resume or modify any existing checkpoint.
"""

import os
import json
import random
import inspect
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from datasets import Dataset
from transformers import (
    AutoTokenizer,
    AutoModelForSeq2SeqLM,
    DataCollatorForSeq2Seq,
    Seq2SeqTrainer,
    Seq2SeqTrainingArguments,
    set_seed,
)
from peft import LoraConfig, get_peft_model, TaskType

BASE_MODEL = "facebook/nllb-200-distilled-600M"
CORPUS_PATH = (
    "/content/drive/MyDrive/Phase3_Viracnon_Viganon_App/"
    "backend/Election_Corpus_Cleaned_and_Split.xlsx"
)
TOKENIZER_PATH = (
    "/content/drive/MyDrive/Phase2_Viracnon_Viganon_LoRA/"
    "checkpoint-1500"
)
OUTPUT_DIR = (
    "/content/drive/MyDrive/Phase2_Viracnon_Viganon_LoRA/"
    "GITHUB_SIX_DIRECTION_RECONSTRUCTION_RUN"
)

SEED = 42
MAX_LENGTH = 128
LANGUAGE_TOKENS = {
    "English": "<2english>",
    "Viracnon": "<2viracnon>",
    "Viganon": "<2viganon>",
}
EXPECTED_TOKEN_IDS = {
    "<2english>": 256204,
    "<2viracnon>": 256205,
    "<2viganon>": 256206,
}
DIRECTIONS = [
    ("English", "Viracnon"),
    ("Viracnon", "English"),
    ("English", "Viganon"),
    ("Viganon", "English"),
    ("Viracnon", "Viganon"),
    ("Viganon", "Viracnon"),
]


def expand_six_directions(corpus):
    rows = []
    for _, row in corpus.iterrows():
        sid = str(row["Sentence_ID"]).strip()
        split = str(row["Split"]).strip().replace("Split ", "").lower()
        if split not in {"train", "validation", "test"}:
            raise ValueError(f"Unexpected split {split!r} for {sid}")
        for source_lang, target_lang in DIRECTIONS:
            source = str(row[source_lang]).strip()
            target = str(row[target_lang]).strip()
            if not source or not target or source.lower() == "nan" or target.lower() == "nan":
                raise ValueError(f"Empty aligned text in {sid}: {source_lang}->{target_lang}")
            rows.append({
                "Sentence_ID": sid,
                "Split": split,
                "source_lang": source_lang,
                "target_lang": target_lang,
                "source_text": source,
                "target_text": target,
            })
    return pd.DataFrame(rows)


def main():
    set_seed(SEED)
    random.seed(SEED)
    np.random.seed(SEED)

    if not torch.cuda.is_available():
        print("WARNING: CUDA is unavailable; training will run on CPU and may be very slow.")

    corpus_file = Path(CORPUS_PATH)
    tokenizer_dir = Path(TOKENIZER_PATH)
    output_dir = Path(OUTPUT_DIR)

    if not corpus_file.is_file():
        raise FileNotFoundError(f"Corpus workbook not found: {corpus_file}")
    if not tokenizer_dir.is_dir():
        raise FileNotFoundError(f"Tokenizer directory not found: {tokenizer_dir}")
    if output_dir.exists() and any(output_dir.iterdir()):
        raise FileExistsError(
            f"Refusing to overwrite non-empty output: {output_dir}. "
            "Set OUTPUT_DIR to a new directory."
        )

    corpus = pd.read_excel(corpus_file, sheet_name="Cleaned Corpus")
    required = ["Sentence_ID", "English", "Viracnon", "Viganon", "Split"]
    missing = [col for col in required if col not in corpus.columns]
    if missing:
        raise ValueError(f"Missing workbook columns: {missing}")
    if corpus[required].isna().any().any():
        raise ValueError("Missing values found in required corpus fields.")
    if corpus["Sentence_ID"].astype(str).duplicated().any():
        raise ValueError("Duplicate Sentence_ID values found.")

    corpus["Split"] = (
        corpus["Split"].astype(str).str.strip()
        .str.replace(r"^Split\\s+", "", regex=True).str.lower()
    )
    counts = corpus["Split"].value_counts().to_dict()
    if counts != {"train": 700, "validation": 150, "test": 150}:
        raise ValueError(f"Expected 700/150/150 triple split; got {counts}")

    pairs = expand_six_directions(corpus)
    train_df = pairs[pairs["Split"] == "train"].copy()
    val_df = pairs[pairs["Split"] == "validation"].copy()
    test_df = pairs[pairs["Split"] == "test"].copy()

    assert len(pairs) == 6000, len(pairs)
    assert len(train_df) == 4200, len(train_df)
    assert len(val_df) == 900, len(val_df)
    assert len(test_df) == 900, len(test_df)

    # Every Sentence_ID must remain in exactly one split.
    split_per_id = pairs.groupby("Sentence_ID")["Split"].nunique()
    if (split_per_id != 1).any():
        raise ValueError("Data leakage: a Sentence_ID occurs in multiple splits.")

    output_dir.mkdir(parents=True, exist_ok=False)
    pairs.to_csv(output_dir / "expanded_six_direction_pairs.csv", index=False)

    tokenizer = AutoTokenizer.from_pretrained(TOKENIZER_PATH, use_fast=True)
    if len(tokenizer) != 256207:
        raise ValueError(f"Expected tokenizer vocab 256207; got {len(tokenizer)}")
    token_ids = {}
    for token, expected_id in EXPECTED_TOKEN_IDS.items():
        actual_id = tokenizer.convert_tokens_to_ids(token)
        if actual_id != expected_id:
            raise ValueError(f"{token}: expected ID {expected_id}, got {actual_id}")
        token_ids[token] = int(actual_id)

    model = AutoModelForSeq2SeqLM.from_pretrained(BASE_MODEL)
    model.resize_token_embeddings(len(tokenizer))
    model.config.use_cache = False

    lora_config = LoraConfig(
        task_type=TaskType.SEQ_2_SEQ_LM,
        r=16,
        lora_alpha=32,
        lora_dropout=0.05,
        target_modules=["q_proj", "v_proj"],
        bias="none",
        trainable_token_indices={
            "model.shared": [
                token_ids["<2english>"],
                token_ids["<2viracnon>"],
                token_ids["<2viganon>"],
            ]
        },
    )
    model = get_peft_model(model, lora_config)
    model.print_trainable_parameters()
    model.gradient_checkpointing_enable()
    if hasattr(model, "enable_input_require_grads"):
        model.enable_input_require_grads()

    def tokenize_batch(batch):
        inputs = []
        for src_lang, tgt_lang, text in zip(
            batch["source_lang"], batch["target_lang"], batch["source_text"]
        ):
            prefix = (
                f"{LANGUAGE_TOKENS[src_lang]} to "
                f"{LANGUAGE_TOKENS[tgt_lang]}: "
            )
            inputs.append(prefix + str(text))
        encoded = tokenizer(inputs, max_length=MAX_LENGTH, truncation=True)
        labels = tokenizer(
            text_target=batch["target_text"],
            max_length=MAX_LENGTH,
            truncation=True,
        )
        encoded["labels"] = labels["input_ids"]
        return encoded

    train_ds = Dataset.from_pandas(train_df.reset_index(drop=True))
    val_ds = Dataset.from_pandas(val_df.reset_index(drop=True))
    train_ds = train_ds.map(
        tokenize_batch, batched=True, remove_columns=train_ds.column_names
    )
    val_ds = val_ds.map(
        tokenize_batch, batched=True, remove_columns=val_ds.column_names
    )

    collator = DataCollatorForSeq2Seq(
        tokenizer=tokenizer,
        model=model,
        label_pad_token_id=-100,
        pad_to_multiple_of=8 if torch.cuda.is_available() else None,
    )

    args_dict = {
        "output_dir": str(output_dir),
        "num_train_epochs": 10,
        "learning_rate": 2e-4,
        "per_device_train_batch_size": 2,
        "per_device_eval_batch_size": 2,
        "gradient_accumulation_steps": 4,
        "warmup_steps": 100,
        "weight_decay": 0.01,
        "optim": "adamw_torch",
        "lr_scheduler_type": "linear",
        "logging_steps": 25,
        "save_strategy": "steps",
        "save_steps": 250,
        "save_total_limit": 3,
        "fp16": torch.cuda.is_available(),
        "bf16": False,
        "gradient_checkpointing": True,
        "max_grad_norm": 1.0,
        "report_to": [],
        "load_best_model_at_end": False,
        "remove_unused_columns": True,
        "dataloader_num_workers": 0,
        "seed": SEED,
        "save_safetensors": True,
    }
    signature = inspect.signature(Seq2SeqTrainingArguments.__init__).parameters
    if "eval_strategy" in signature:
        args_dict["eval_strategy"] = "steps"
    else:
        args_dict["evaluation_strategy"] = "steps"
    args_dict["eval_steps"] = 250

    training_args = Seq2SeqTrainingArguments(**args_dict)
    trainer_kwargs = {
        "model": model,
        "args": training_args,
        "train_dataset": train_ds,
        "eval_dataset": val_ds,
        "data_collator": collator,
    }
    trainer_signature = inspect.signature(Seq2SeqTrainer.__init__).parameters
    if "processing_class" in trainer_signature:
        trainer_kwargs["processing_class"] = tokenizer
    else:
        trainer_kwargs["tokenizer"] = tokenizer

    trainer = Seq2SeqTrainer(**trainer_kwargs)

    metadata = {
        "status": "reconstructed_reproducibility_script_not_original_run_log",
        "base_model": BASE_MODEL,
        "aligned_triples": len(corpus),
        "expanded_pairs": len(pairs),
        "train_pairs": len(train_df),
        "validation_pairs": len(val_df),
        "test_pairs_reserved_for_evaluation": len(test_df),
        "directions": [f"{src}->{tgt}" for src, tgt in DIRECTIONS],
        "language_tokens": LANGUAGE_TOKENS,
        "token_ids": token_ids,
        "lora": {
            "r": 16, "alpha": 32, "dropout": 0.05,
            "target_modules": ["q_proj", "v_proj"],
        },
        "training": {
            "epochs": 10, "learning_rate": 0.0002,
            "batch_size": 2, "gradient_accumulation_steps": 4,
            "warmup_steps": 100, "weight_decay": 0.01,
            "optimizer": "adamw_torch", "seed": SEED,
        },
        "note": (
            "This file reconstructs the six-direction pipeline from notebook "
            "cells. It does not establish that this exact script produced the "
            "reported historical checkpoint or metrics."
        ),
    }
    (output_dir / "run_metadata.json").write_text(
        json.dumps(metadata, indent=2), encoding="utf-8"
    )

    print("Six-direction dataset ready:")
    print(f"  train={len(train_ds)} validation={len(val_ds)} test_reserved={len(test_df)}")
    print("Training begins only when this script is executed.")
    trainer.train()

    final_dir = output_dir / "final_adapter"
    trainer.model.save_pretrained(final_dir)
    tokenizer.save_pretrained(final_dir)
    trainer.save_state()
    print("TRAINING COMPLETE:", final_dir)


if __name__ == "__main__":
    main()
