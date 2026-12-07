"""Conservative cleaning and split helper for aligned triples.

Expected CSV columns: Sentence_ID, English, Viracnon, Viganon.
If a Split column exists, it is preserved. This script never invents translations.
"""
from pathlib import Path
import re
import pandas as pd

INPUT = Path("corpus.csv")
OUT = Path("cleaned")
OUT.mkdir(exist_ok=True)
LANGS = ["English", "Viracnon", "Viganon"]

def clean(value):
    if pd.isna(value):
        return ""
    # Collapse all whitespace (spaces, tabs, and line breaks) to one space.
    return re.sub(r"\\s+", " ", str(value)).strip()

df = pd.read_csv(INPUT, dtype=str).fillna("")
required = ["Sentence_ID", *LANGS]
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Missing required columns: {missing}")

for col in LANGS:
    df[col] = df[col].map(clean)

df = df.drop_duplicates(subset=["Sentence_ID"])
complete = df[df[LANGS].ne("").all(axis=1)].copy()

if "Split" not in complete.columns:
    ids = complete["Sentence_ID"].drop_duplicates().sample(frac=1, random_state=42).tolist()
    n = len(ids)
    train_end, val_end = int(n * .70), int(n * .85)
    split_map = {sid: "Train" for sid in ids[:train_end]}
    split_map.update({sid: "Validation" for sid in ids[train_end:val_end]})
    split_map.update({sid: "Test" for sid in ids[val_end:]})
    complete["Split"] = complete["Sentence_ID"].map(split_map)

complete.to_csv(OUT / "cleaned_corpus.csv", index=False, encoding="utf-8-sig")
for split in ["Train", "Validation", "Test"]:
    complete[complete["Split"].str.casefold() == split.casefold()].to_csv(
        OUT / f"{split.lower()}.csv", index=False, encoding="utf-8-sig"
    )
print(f"Input rows: {len(df)} | Complete aligned triples: {len(complete)}")
print(complete["Split"].value_counts(dropna=False))
