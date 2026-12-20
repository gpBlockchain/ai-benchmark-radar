"""LiveBench 2.0 static CSV collector with auto-detected latest release date."""

from __future__ import annotations

import io
import re
import pandas as pd

from sources.base import BoardResult, ModelEntry, make_session, now_iso, parse_float

HOME_URL = "https://livebench.ai/"
FALLBACK_DATE = "20261216"


def _detect_latest_date(session, timeout: int) -> str:
    try:
        home = session.get(HOME_URL, timeout=timeout)
        home.raise_for_status()
        js_matches = re.findall(r'src="([^"]*main\.[^"]+\.js[^"]*)"', home.text)
        for js_rel in js_matches[:2]:
            js_url = js_rel if js_rel.startswith("http") else f"https://livebench.ai/{js_rel.lstrip('./')}"
            jr = session.get(js_url, timeout=timeout)
            if jr.ok:
                dates = sorted(set(re.findall(r"202[5-9](?:0[1-9]|1[0-2])(?:0[1-9]|[12]\d|3[01])", jr.text)))
                if dates:
                    return dates[-1]
    except Exception:
        pass
    return FALLBACK_DATE


def parse_livebench_csv(csv_text: str, date_str: str) -> BoardResult:
    df = pd.read_csv(io.StringIO(csv_text))
    if "model" not in df.columns:
        raise ValueError(f"Unexpected LiveBench columns: {list(df.columns)}")
    score_cols = [c for c in df.columns if c != "model"]
    rows = []
    for _, r in df.iterrows():
        model = str(r["model"]).strip()
        vals = [parse_float(r[c]) for c in score_cols]
        nums = [v for v in vals if v is not None]
        if not model or not nums:
            continue
        avg = sum(nums) / len(nums)
        extra = {c: round(v, 1) for c, v in zip(score_cols, vals) if v is not None}
        rows.append((model, avg, extra))

    rows.sort(key=lambda x: x[1], reverse=True)
    updated_at = f"{date_str[:4]}-{date_str[4:6]}-{date_str[6:8]}" if len(date_str) == 8 else date_str
    entries = [
        ModelEntry(
            rank=idx,
            model=m,
            score=avg,
            score_display=f"{avg:.1f}",
            extra=extra,
        )
        for idx, (m, avg, extra) in enumerate(rows[:30], start=1)
    ]
    return BoardResult(
        id="livebench_2",
        name="LiveBench 2.0 (Global Average)",
        category="general",
        source_url="https://livebench.ai/",
        metric="Global Avg",
        higher_is_better=True,
        updated_at=updated_at,
        fetched_at=now_iso(),
        total_models=len(rows),
        entries=entries,
    )


def collect(timeout: int = 30) -> list[BoardResult]:
    session = make_session()
    date_str = _detect_latest_date(session, timeout)
    csv_url = f"https://livebench.ai/data/{date_str}/table.csv"
    resp = session.get(csv_url, timeout=timeout)
    if not resp.ok and date_str != FALLBACK_DATE:
        date_str = FALLBACK_DATE
        resp = session.get(f"https://livebench.ai/data/{FALLBACK_DATE}/table.csv", timeout=timeout)
    resp.raise_for_status()
    return [parse_livebench_csv(resp.text, date_str)]
