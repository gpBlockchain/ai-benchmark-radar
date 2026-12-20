"""Vectara Hallucination Leaderboard via HuggingFace parquet API."""

from __future__ import annotations

import io
import pandas as pd

from sources.base import BoardResult, ModelEntry, make_session, now_iso, parse_float

PARQUET_URL = "https://huggingface.co/api/datasets/vectara/results/parquet/default/train/0.parquet"


def collect(timeout: int = 30) -> list[BoardResult]:
    session = make_session()
    resp = session.get(PARQUET_URL, timeout=timeout)
    resp.raise_for_status()
    df = pd.read_parquet(io.BytesIO(resp.content))

    rows = []
    for _, r in df.iterrows():
        cfg = r.get("config") or {}
        res = r.get("results") or {}
        if not isinstance(cfg, dict) or not isinstance(res, dict):
            continue
        model = str(cfg.get("model_name") or "").strip()
        hr_obj = res.get("hallucination_rate")
        hr = parse_float(hr_obj.get("hallucination_rate") if isinstance(hr_obj, dict) else hr_obj)
        if not model or hr is None:
            continue
        org = model.split("/")[0] if "/" in model else ""
        fc_obj = res.get("factual_consistency_rate")
        fc = parse_float(fc_obj.get("factual_consistency_rate") if isinstance(fc_obj, dict) else fc_obj)
        extra = {"factual_consistency": round(fc, 1)} if fc is not None else {}
        rows.append((model, org, hr, extra))

    # Lower hallucination rate is better!
    best: dict[str, tuple[str, str, float, dict]] = {}
    for item in rows:
        if item[0] not in best or item[2] < best[item[0]][2]:
            best[item[0]] = item

    sorted_rows = sorted(best.values(), key=lambda x: x[2], reverse=False)
    entries = [
        ModelEntry(
            rank=idx,
            model=m,
            organization=o,
            score=s,
            score_display=f"{s:.1f}%",
            extra=ex,
        )
        for idx, (m, o, s, ex) in enumerate(sorted_rows[:30], start=1)
    ]

    return [
        BoardResult(
            id="vectara_hallucination",
            name="Vectara Hallucination Rate (Lower is Better)",
            category="safety_hallucination",
            source_url="https://huggingface.co/spaces/vectara/leaderboard",
            metric="Hallucination (%)",
            higher_is_better=False,
            updated_at="",
            fetched_at=now_iso(),
            total_models=len(sorted_rows),
            entries=entries,
        )
    ]
