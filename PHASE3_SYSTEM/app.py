import os
import sqlite3
import time
from pathlib import Path
from typing import Optional

import torch
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field
from starlette.requests import Request
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from peft import PeftModel

BASE_MODEL = os.getenv("BASE_MODEL", "facebook/nllb-200-distilled-600M")
ADAPTER_PATH = os.getenv("ADAPTER_PATH", "./adapter")
DB_PATH = os.getenv("DB_PATH", "./feedback.db")
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

# NLLB has no dedicated Viracnon language token. The project notebook uses
# bcl_Latn (Central Bikol) as a documented proxy, not native Viracnon support.
LANGUAGES = {"Viracnon": "bcl_Latn", "English": "eng_Latn"}

app = FastAPI(
    title="Viracnon-English Translation API",
    version="1.0.0",
    description="Phase 3 API and web interface for the Viracnon-English LoRA project.",
)
templates = Jinja2Templates(directory="templates")
tokenizer = None
model = None
model_load_error = None
adapter_loaded = False


class TranslateRequest(BaseModel):
    source_text: str = Field(..., min_length=1, max_length=2000)
    source_lang: str = "bcl_Latn"
    target_lang: str = "eng_Latn"


class FeedbackRequest(BaseModel):
    source_text: str = Field(..., min_length=1, max_length=2000)
    translated_text: str = Field(..., min_length=1, max_length=4000)
    source_lang: str = "bcl_Latn"
    target_lang: str = "eng_Latn"
    comment: Optional[str] = Field(default=None, max_length=1000)


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS translation_feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_text TEXT NOT NULL,
                translated_text TEXT NOT NULL,
                source_lang TEXT NOT NULL,
                target_lang TEXT NOT NULL,
                comment TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()


def load_model():
    global tokenizer, model, model_load_error, adapter_loaded
    try:
        tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)
        base = AutoModelForSeq2SeqLM.from_pretrained(
            BASE_MODEL,
            torch_dtype=torch.float16 if DEVICE == "cuda" else torch.float32,
        )
        adapter_dir = Path(ADAPTER_PATH)
        if adapter_dir.is_dir() and any(adapter_dir.iterdir()):
            model = PeftModel.from_pretrained(base, str(adapter_dir))
            adapter_loaded = True
        else:
            # API may start for UI testing, but this is base-model inference only.
            model = base
            adapter_loaded = False
        model.to(DEVICE)
        model.eval()
    except Exception as exc:
        model_load_error = str(exc)
        model = None
        tokenizer = None
        adapter_loaded = False


@app.on_event("startup")
def startup():
    init_db()
    load_model()


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "adapter_loaded": adapter_loaded},
    )


@app.get("/health")
def health():
    return {
        "status": "ok" if model is not None else "model_not_loaded",
        "device": DEVICE,
        "adapter_loaded": adapter_loaded,
        "model_error": model_load_error,
    }


@app.post("/api/v1/translate")
def translate(payload: TranslateRequest):
    if model is None or tokenizer is None:
        raise HTTPException(
            status_code=503,
            detail=f"Translation model is unavailable. Check model files and dependencies. {model_load_error or ''}",
        )
    if payload.source_lang not in set(LANGUAGES.values()):
        raise HTTPException(status_code=400, detail="Unsupported source_lang.")
    if payload.target_lang not in set(LANGUAGES.values()):
        raise HTTPException(status_code=400, detail="Unsupported target_lang.")
    if payload.source_lang == payload.target_lang:
        raise HTTPException(status_code=400, detail="Source and target languages must be different.")

    start = time.perf_counter()
    try:
        tokenizer.src_lang = payload.source_lang
        encoded = tokenizer(
            payload.source_text,
            return_tensors="pt",
            truncation=True,
            max_length=256,
        ).to(DEVICE)
        target_id = tokenizer.convert_tokens_to_ids(payload.target_lang)
        with torch.inference_mode():
            generated = model.generate(
                **encoded,
                forced_bos_token_id=target_id,
                max_new_tokens=256,
                num_beams=4,
                return_dict_in_generate=True,
                output_scores=True,
            )
            translated_text = tokenizer.batch_decode(
                generated.sequences, skip_special_tokens=True
            )[0]
            transition_scores = model.compute_transition_scores(
                generated.sequences, generated.scores, normalize_logits=True
            )
            valid_scores = transition_scores[0]
            valid_scores = valid_scores[torch.isfinite(valid_scores)]
            confidence = (
                float(torch.exp(valid_scores.mean()).item())
                if valid_scores.numel() else 0.0
            )
        latency_ms = (time.perf_counter() - start) * 1000
        return {
            "status": "success",
            "translated_text": translated_text,
            "confidence_score": round(confidence, 4),
            "inference_latency_ms": round(latency_ms, 2),
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Translation failed: {exc}")


@app.post("/api/v1/feedback")
def report_feedback(payload: FeedbackRequest):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.execute(
                """INSERT INTO translation_feedback
                (source_text, translated_text, source_lang, target_lang, comment)
                VALUES (?, ?, ?, ?, ?)""",
                (
                    payload.source_text, payload.translated_text,
                    payload.source_lang, payload.target_lang, payload.comment,
                ),
            )
            conn.commit()
            feedback_id = cursor.lastrowid
        return {
            "status": "success",
            "message": "Feedback recorded.",
            "feedback_id": feedback_id,
        }
    except sqlite3.Error as exc:
        raise HTTPException(status_code=500, detail=f"Could not save feedback: {exc}")


@app.get("/api/v1/feedback/count")
def feedback_count():
    with sqlite3.connect(DB_PATH) as conn:
        count = conn.execute(
            "SELECT COUNT(*) FROM translation_feedback"
        ).fetchone()[0]
    return {"feedback_count": count}
