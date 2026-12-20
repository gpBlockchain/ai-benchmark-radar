"""Clinical Benchmarks composite index CSV collector."""

from __future__ import annotations

import io
import pandas as pd

from sources.base import BoardResult, ModelEntry, make_session, now_iso, parse_float

CSV_URL = "https://clinicalbenchmarks.ai/data/index.csv"


def collect(timeout: int = 25) -> list[BoardResult]:
    session = make_session()
    resp = session.get(CSV_URL, timeout=timeout)
    resp.raise_for_status()
    df = pd.read_csv(io.StringIO(resp.text))

    rows = []
    for _, r in df.iterrows():
        model = str(r.get("name") or r.get("model") or "").strip()
        org = str(r.get("lab") or "").strip()
        score = parse_float(r.get("score"))
        if not model or score is None:
            continue
        extra = {}
        boards = parse_float(r.get("boards"))
        of = parse_float(r.get("of"))
        if boards is not None and of is not None:
            extra["coverage"] = f"{int(boards)}/{int(of)}"
        rows.append((model, org, score, extra))

    rows.sort(key=lambda x: x[2], reverse=True)
    entries = [
        ModelEntry(
            rank=idx,
            model=m,
            organization=o,
            score=s,
            score_display=f"{s:.1f}",
            extra=ex,
        )
        for idx, (m, o, s, ex) in enumerate(rows[:30], start=1)
    ]

    return [
        BoardResult(
            id="clinical_benchmarks",
            name="Clinical Benchmarks (Medical Composite Index)",
            category="domain",
            source_url="https://clinicalbenchmarks.ai/",
            metric="Index Score",
            higher_is_better=True,
            updated_at="",
            fetched_at=now_iso(),
            total_models=len(rows),
            entries=entries,
        )
    ]
