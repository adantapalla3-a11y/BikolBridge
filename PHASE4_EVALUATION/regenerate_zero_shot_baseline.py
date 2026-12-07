#!/usr/bin/env python3
"""Rebuild the six-direction zero-shot NLLB baseline from the authoritative corpus.

This script intentionally does not load a LoRA adapter. It uses the base NLLB
checkpoint and the project's tokenizer. Supply the exact source/target tokens
used by the project in a JSON mapping; do not guess custom Viracnon/Viganon IDs.

Example:
python regenerate_zero_shot_baseline.py \
  --workbook /content/drive/MyDrive/Election_Corpus_Cleaned_and_Split.xlsx \
  --tokenizer /content/drive/MyDrive/Phase2_Viracnon_Viganon_LoRA/tokenizer \
  --token-map language_tokens.json \
  --output-dir /content/drive/MyDrive/BIKOLBRIDGE_BASELINE_REGENERATED

The script exports the exact 900 source/reference rows before inference, then
writes baseline predictions and direction-level metrics.
"""
import argparse
import json
from pathlib import Path

import pandas as pd

DIRECTIONS = [
    ("English", "Viracnon", "English"),
    ("English", "Viganon", "English"),
    ("Viracnon", "English", "Viracnon"),
    ("Viracnon", "Viganon", "Viracnon"),
    ("Viganon", "English", "Viganon"),
    ("Viganon", "Viracnon", "Viganon"),
]

def build_test_pairs(workbook):
    df = pd.read_excel(workbook, sheet_name="Cleaned Corpus")
    required = {"Sentence_ID", "English", "Viracnon", "Viganon", "Split"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing workbook columns: {sorted(missing)}")
    test = df[df["Split"].astype(str).str.strip().str.lower().eq("test")].copy()
    if len(test) != 150:
        raise ValueError(f"Expected 150 held-out triples; found {len(test)}")
    rows = []
    for _, row in test.iterrows():
        for src, tgt, _ in DIRECTIONS:
            rows.append({
                "sentence_id": str(row["Sentence_ID"]),
                "source_lang": src,
                "target_lang": tgt,
                "source_text": str(row[src]).strip(),
                "expected": str(row[tgt]).strip(),
            })
    out = pd.DataFrame(rows)
    if len(out) != 900 or out[["source_text", "expected"]].isna().any().any():
        raise ValueError("Test pair construction failed completeness checks")
    if (out["source_text"].str.lower() == "nan").any() or (out["expected"].str.lower() == "nan").any():
        raise ValueError("Literal NaN text found in test pairs")
    return out

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--workbook", required=True)
    p.add_argument("--tokenizer", required=True)
    p.add_argument("--token-map", required=True)
    p.add_argument("--output-dir", required=True)
    p.add_argument("--batch-size", type=int, default=8)
    p.add_argument("--max-source-length", type=int, default=256)
    p.add_argument("--max-new-tokens", type=int, default=128)
    args = p.parse_args()

    outdir = Path(args.output_dir)
    outdir.mkdir(parents=True, exist_ok=True)
    pairs = build_test_pairs(args.workbook)
    input_csv = outdir / "zero_shot_test_inputs_900.csv"
    pairs.to_csv(input_csv, index=False, encoding="utf-8-sig")
    print(f"INPUT EXPORT: {input_csv} | ROWS={len(pairs)}")
    print(pairs.groupby(["source_lang", "target_lang"]).size().to_string())

    with open(args.token_map, encoding="utf-8") as f:
        token_map = json.load(f)
    for lang in ["English", "Viracnon", "Viganon"]:
        if lang not in token_map or not token_map[lang]:
            raise ValueError(f"Token map must define a non-empty token for {lang}")

    import torch
    from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(args.tokenizer)
    print("TOKENIZER SPECIAL TOKENS:", tokenizer.additional_special_tokens)
    token_ids = {}
    for lang, token in token_map.items():
        token_id = tokenizer.convert_tokens_to_ids(token)
        if token_id is None or token_id == tokenizer.unk_token_id:
            raise ValueError(f"Token {token!r} for {lang} is not in supplied tokenizer")
        token_ids[lang] = int(token_id)

    # No PEFT adapter is loaded: this is the unadapted base-model control.
    model = AutoModelForSeq2SeqLM.from_pretrained("facebook/nllb-200-distilled-600M")
    if model.get_input_embeddings().num_embeddings != len(tokenizer):
        model.resize_token_embeddings(len(tokenizer))
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model.to(device)
    model.eval()

    predictions = [None] * len(pairs)
    for (src, tgt), group in pairs.groupby(["source_lang", "target_lang"], sort=False):
        tokenizer.src_lang = token_map[src]
        forced_bos_token_id = token_ids[tgt]
        texts = group["source_text"].tolist()
        generated = []
        for start in range(0, len(texts), args.batch_size):
            batch_texts = texts[start:start + args.batch_size]
            enc = tokenizer(
                batch_texts, return_tensors="pt", padding=True, truncation=True,
                max_length=args.max_source_length
            ).to(device)
            with torch.inference_mode():
                output = model.generate(
                    **enc,
                    forced_bos_token_id=forced_bos_token_id,
                    max_new_tokens=args.max_new_tokens,
                    num_beams=4,
                    do_sample=False
                )
            generated.extend(tokenizer.batch_decode(output, skip_special_tokens=True))
        for row_index, prediction in zip(group.index.tolist(), generated):
            predictions[row_index] = prediction

    if any(prediction is None for prediction in predictions):
        raise RuntimeError("One or more test rows did not receive a baseline prediction")
    pairs["baseline_prediction"] = predictions
    pairs["baseline_correct"] = (
        pairs["expected"].astype(str).str.strip()
        == pairs["baseline_prediction"].astype(str).str.strip()
    )
    pairs["baseline_type"] = "Unadapted facebook/nllb-200-distilled-600M; no LoRA adapter"
    pred_path = outdir / "PHASE4_ZERO_SHOT_BASELINE_REGENERATED_900.csv"
    pairs.to_csv(pred_path, index=False, encoding="utf-8-sig")

    summary = []
    for (src, tgt), group in pairs.groupby(["source_lang", "target_lang"], sort=False):
        summary.append({
            "source_lang": src, "target_lang": tgt, "samples": len(group),
            "exact_matches": int(group["baseline_correct"].sum()),
            "exact_match_percent": round(group["baseline_correct"].mean() * 100, 4)
        })
    metrics = pd.DataFrame(summary)
    metrics.to_csv(outdir / "PHASE4_ZERO_SHOT_BASELINE_REGENERATED_METRICS.csv", index=False)
    print("\nBASELINE PREDICTIONS:", pred_path)
    print(metrics.to_string(index=False))
    print("\nAUDIT: rows=", len(pairs),
          "| null source=", int(pairs.source_text.isna().sum()),
          "| null prediction=", int(pairs.baseline_prediction.isna().sum()),
          "| directions=", pairs.groupby(["source_lang","target_lang"]).ngroups)

if __name__ == "__main__":
    main()
