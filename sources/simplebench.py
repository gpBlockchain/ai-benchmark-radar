"""SimpleBench static JS collector."""

from __future__ import annotations

import re

from sources.base import BoardResult, ModelEntry, make_session, now_iso, parse_float

JS_URL = "https://simple-bench.com/static/js/leaderboard-data.js"


def parse_simplebench_js(text: str) -> BoardResult:
    entries_raw = []
    latest_date = ""
    for obj in re.findall(r"\{[^{}]+\}", text):
        m_model = re.search(r'model\s*:\s*["\x27]([^"\x27]+)["\x27]', obj)
        m_score = re.search(r'score\s*:\s*["\x27]([^"\x27]+)["\x27]', obj)
        if not m_model or not m_score:
            continue
        model = m_model.group(1).strip()
        if "human" in model.lower():
            continue
        score = parse_float(m_score.group(1))
        if score is None:
            continue
        m_org = re.search(r'organization\s*:\s*["\x27]([^"\x27]*)["\x27]', obj)
        m_date = re.search(r'dateAdded\s*:\s*["\x27]([^"\x27]+)["\x27]', obj)
        org = m_org.group(1).strip() if m_org else ""
        dt = m_date.group(1).strip()[:10] if m_date else ""
        if dt and dt > latest_date:
            latest_date = dt
        entries_raw.append((model, org, score, dt))

    entries_raw.sort(key=lambda x: x[2], reverse=True)
    entries = [
        ModelEntry(
            rank=idx,
            model=m,
            organization=o,
            score=s,
            score_display=f"{s:.1f}%",
            extra={"date": d} if d else {},
        )
        for idx, (m, o, s, d) in enumerate(entries_raw[:30], start=1)
    ]

    return BoardResult(
        id="simplebench",
        name="SimpleBench (Commonsense Reasoning)",
        category="reasoning_math",
        source_url="https://simple-bench.com/",
        metric="Score (%)",
        higher_is_better=True,
        updated_at=latest_date,
        fetched_at=now_iso(),
        total_models=len(entries_raw),
        entries=entries,
    )


def collect(timeout: int = 25) -> list[BoardResult]:
    session = make_session()
    resp = session.get(JS_URL, timeout=timeout)
    resp.raise_for_status()
    return [parse_simplebench_js(resp.text)]
