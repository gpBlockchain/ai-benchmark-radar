"""SWE-bench Live JSONL collector."""

from __future__ import annotations

import json

from sources.base import BoardResult, ModelEntry, make_session, now_iso

JSONL_URL = "https://swe-bench-live.github.io/reports-0605.jsonl"


def collect(timeout: int = 30) -> list[BoardResult]:
    session = make_session()
    resp = session.get(JSONL_URL, timeout=timeout)
    resp.raise_for_status()

    by_set: dict[str, list[tuple[str, float, str, dict]]] = {}
    latest_date = ""
    for line in resp.text.splitlines():
        line = line.strip()
        if not line:
            continue
        rec = json.loads(line)
        name = str(rec.get("name") or "").strip()
        resolved = rec.get("resolved")
        total = rec.get("total")
        split = str(rec.get("set") or "lite").strip().lower()
        dt = str(rec.get("date") or "")[:10]
        if dt > latest_date:
            latest_date = dt
        if not name or resolved is None or not total:
            continue
        resolved_cnt = len(resolved) if isinstance(resolved, list) else int(resolved)
        total_cnt = len(total) if isinstance(total, list) else int(total)
        if total_cnt <= 0:
            continue
        pct = (float(resolved_cnt) / float(total_cnt)) * 100.0
        by_set.setdefault(split, []).append(
            (name, pct, dt, {"resolved": resolved_cnt, "total": total_cnt})
        )

    target_split = "lite" if "lite" in by_set else max(by_set, key=lambda k: len(by_set[k]))
    rows = by_set[target_split]
    rows.sort(key=lambda x: x[1], reverse=True)

    seen: set[str] = set()
    deduped = []
    for item in rows:
        if item[0] in seen:
            continue
        seen.add(item[0])
        deduped.append(item)

    entries = [
        ModelEntry(
            rank=idx,
            model=name,
            score=pct,
            score_display=f"{pct:.1f}%",
            extra={**ex, "date": dt},
        )
        for idx, (name, pct, dt, ex) in enumerate(deduped[:30], start=1)
    ]

    return [
        BoardResult(
            id="swe_bench_live",
            name=f"SWE-bench Live ({target_split})",
            category="coding_agent",
            source_url="https://swe-bench-live.github.io/",
            metric="Resolved (%)",
            higher_is_better=True,
            updated_at=latest_date,
            fetched_at=now_iso(),
            total_models=len(deduped),
            entries=entries,
        )
    ]
