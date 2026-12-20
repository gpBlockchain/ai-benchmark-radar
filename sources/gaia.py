"""GAIA general assistant benchmark via HuggingFace parquet API."""

from __future__ import annotations

import io
import pandas as pd

from sources.base import BoardResult, ModelEntry, make_session, now_iso, parse_float

PARQUET_URL = "https://huggingface.co/api/datasets/gaia-benchmark/results_public/parquet/2023/validation/0.parquet"


def collect(timeout: int = 30) -> list[BoardResult]:
    session = make_session()
    resp = session.get(PARQUET_URL, timeout=timeout)
    resp.raise_for_status()
    df = pd.read_parquet(io.BytesIO(resp.content))

    rows = []
    latest_date = ""
    for _, r in df.iterrows():
        model = str(r.get("model") or "").strip()
        sc = parse_float(r.get("score"))
        if not model or sc is None:
            continue
        if sc <= 1.05:
            sc *= 100.0
        org = str(r.get("organisation") or "").strip()
        dt = str(r.get("date") or "")[:10]
        if dt and dt > latest_date:
            latest_date = dt
        rows.append((model, org, sc, dt))

    best: dict[str, tuple[str, str, float, str]] = {}
    for item in rows:
        if item[0] not in best or item[2] > best[item[0]][2]:
            best[item[0]] = item

    sorted_rows = sorted(best.values(), key=lambda x: x[2], reverse=True)
    entries = [
        ModelEntry(
            rank=idx,
            model=m,
            organization=o,
            score=s,
            score_display=f"{s:.1f}%",
            extra={"date": d} if d else {},
        )
        for idx, (m, o, s, d) in enumerate(sorted_rows[:30], start=1)
    ]

    return [
        BoardResult(
            id="gaia_validation",
            name="GAIA (Validation)",
            category="coding_agent",
            source_url="https://huggingface.co/spaces/gaia-benchmark/leaderboard",
            metric="Accuracy (%)",
            higher_is_better=True,
            updated_at=latest_date,
            fetched_at=now_iso(),
            total_models=len(sorted_rows),
            entries=entries,
        )
    ]
