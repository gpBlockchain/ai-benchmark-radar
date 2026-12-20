"""Epoch AI benchmark_data.zip collector (ECI, FrontierMath, GPQA, HLE, SimpleQA, Fiction.liveBench)."""

from __future__ import annotations

import io
import zipfile
import pandas as pd

from sources.base import BoardResult, ModelEntry, make_session, now_iso, parse_float

ZIP_URL = "https://epoch.ai/data/benchmark_data.zip"

TARGETS = [
    ("epoch_capabilities_index/eci_scores.csv", "epoch_eci", "Epoch Capabilities Index (ECI)", "general", "ECI Score", False, "https://epoch.ai/benchmarks/eci"),
    ("frontiermath_tiers_1_3_v2.csv", "epoch_frontiermath_t13", "Epoch FrontierMath (Tiers 1-3 v2)", "reasoning_math", "Accuracy (%)", True, "https://epoch.ai/benchmarks/frontiermath"),
    ("frontiermath_tier_4_v2.csv", "epoch_frontiermath_t4", "Epoch FrontierMath (Tier 4 v2)", "reasoning_math", "Accuracy (%)", True, "https://epoch.ai/benchmarks/frontiermath"),
    ("gpqa_diamond.csv", "epoch_gpqa_diamond", "GPQA Diamond (Epoch AI)", "reasoning_math", "Accuracy (%)", True, "https://epoch.ai/benchmarks/gpqa-diamond"),
    ("hle_external.csv", "epoch_hle", "Humanity's Last Exam (Epoch Mirror)", "reasoning_math", "Accuracy (%)", True, "https://epoch.ai/benchmarks"),
    ("simpleqa_verified.csv", "epoch_simpleqa_verified", "SimpleQA Verified (Epoch AI)", "safety_hallucination", "Accuracy (%)", True, "https://epoch.ai/benchmarks"),
    ("fictionlivebench_external.csv", "epoch_fictionlivebench", "Fiction.liveBench (Epoch Mirror)", "safety_hallucination", "Score (%)", True, "https://epoch.ai/benchmarks"),
]


def _pick_col(columns: list[str], candidates: list[str]) -> str | None:
    lower_map = {c.lower().strip(): c for c in columns}
    for cand in candidates:
        if cand.lower() in lower_map:
            return lower_map[cand.lower()]
    for c in columns:
        cl = c.lower()
        for cand in candidates:
            if cand.lower() in cl:
                return c
    return None


def parse_epoch_csv(
    df: pd.DataFrame,
    board_id: str,
    name: str,
    category: str,
    metric: str,
    is_percent: bool,
    source_url: str,
) -> BoardResult:
    cols = list(df.columns)
    model_col = _pick_col(cols, ["Model version", "Model", "model_name", "name"])
    score_col = _pick_col(
        cols,
        [
            "ECI Score",
            "ECI",
            "Best score (across scorers)",
            "mean_score",
            "Mean score",
            "Accuracy",
            "Score (%)",
            "Score",
            "score",
            "Value",
        ],
    )
    org_col = _pick_col(cols, ["Organization", "organization", "Org"])
    date_col = _pick_col(cols, ["Release date", "Date", "Started at"])

    if not model_col or not score_col:
        raise ValueError(f"Missing model/score column in {board_id}: {cols}")

    rows = []
    latest_date = ""
    for _, r in df.iterrows():
        m = str(r.get(model_col, "") or "").strip()
        sc = parse_float(r.get(score_col))
        if not m or sc is None:
            continue
        org = str(r.get(org_col, "") or "").strip() if org_col else ""
        if org == "nan":
            org = ""
        dt = str(r.get(date_col, "") or "").strip()[:10] if date_col else ""
        if dt and dt != "nan" and dt > latest_date:
            latest_date = dt
        rows.append((m, org, sc, dt))

    if is_percent and rows and max(x[2] for x in rows) <= 1.05:
        rows = [(m, o, s * 100.0, d) for m, o, s, d in rows]

    best: dict[str, tuple[str, str, float, str]] = {}
    for item in rows:
        m = item[0]
        if m not in best or item[2] > best[m][2]:
            best[m] = item

    sorted_rows = sorted(best.values(), key=lambda x: x[2], reverse=True)
    entries = [
        ModelEntry(
            rank=idx,
            model=m,
            organization=o,
            score=s,
            score_display=f"{s:.1f}%" if is_percent else f"{s:.1f}",
            extra={"release_date": d} if d and d != "nan" else {},
        )
        for idx, (m, o, s, d) in enumerate(sorted_rows[:30], start=1)
    ]

    return BoardResult(
        id=board_id,
        name=name,
        category=category,
        source_url=source_url,
        metric=metric,
        higher_is_better=True,
        updated_at=latest_date,
        fetched_at=now_iso(),
        total_models=len(sorted_rows),
        entries=entries,
    )


def collect(timeout: int = 60) -> list[BoardResult]:
    session = make_session()
    resp = session.get(ZIP_URL, timeout=timeout)
    resp.raise_for_status()
    zf = zipfile.ZipFile(io.BytesIO(resp.content))
    available = set(zf.namelist())

    results: list[BoardResult] = []
    for csv_path, board_id, name, category, metric, is_pct, url in TARGETS:
        if csv_path not in available:
            continue
        try:
            with zf.open(csv_path) as fh:
                df = pd.read_csv(fh)
            board = parse_epoch_csv(df, board_id, name, category, metric, is_pct, url)
            if board.entries:
                results.append(board)
        except Exception:
            continue

    if not results:
        raise RuntimeError("No Epoch AI benchmark CSVs parsed from zip")
    return results
