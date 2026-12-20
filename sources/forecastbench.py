"""ForecastBench tournament leaderboard JS collector."""

from __future__ import annotations

import ast
import re

from sources.base import BoardResult, ModelEntry, make_session, now_iso, parse_float

JS_URL = "https://www.forecastbench.org/assets/js/leaderboard_tournament_full.js"


def parse_forecastbench_js(text: str) -> BoardResult:
    m = re.search(r"const\s+data\s*=\s*(\[\s*\{.*?\}\s*\])\s*;", text, re.S)
    if not m:
        raise ValueError("Could not locate const data = [...] in ForecastBench JS")
    raw_list = ast.literal_eval(m.group(1))

    rows = []
    for item in raw_list:
        if not isinstance(item, dict):
            continue
        model = str(item.get("Model") or "").strip()
        org = str(item.get("Model Organization") or "").strip()
        score = parse_float(item.get("Overall") if "Overall" in item else item.get("Dataset"))
        if not model or score is None:
            continue
        rows.append((model, org, score))

    rows.sort(key=lambda x: x[2], reverse=True)
    entries = [
        ModelEntry(
            rank=idx,
            model=m,
            organization=o,
            score=s,
            score_display=f"{s:.1f}",
        )
        for idx, (m, o, s) in enumerate(rows[:30], start=1)
    ]

    return BoardResult(
        id="forecastbench_tournament",
        name="ForecastBench (Tournament Overall)",
        category="domain",
        source_url="https://www.forecastbench.org/leaderboards/",
        metric="Overall Score",
        higher_is_better=True,
        updated_at="",
        fetched_at=now_iso(),
        total_models=len(rows),
        entries=entries,
    )


def collect(timeout: int = 30) -> list[BoardResult]:
    session = make_session()
    resp = session.get(JS_URL, timeout=timeout)
    resp.raise_for_status()
    return [parse_forecastbench_js(resp.text)]
