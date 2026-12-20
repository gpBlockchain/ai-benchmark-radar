"""OSWorld 2.0 official leaderboard JSON collector."""

from __future__ import annotations

from sources.base import BoardResult, ModelEntry, make_session, now_iso, parse_float

JSON_URL = "https://osworld-v2.xlang.ai/static/data/leaderboard/official-results.json"


def collect(timeout: int = 30) -> list[BoardResult]:
    session = make_session()
    resp = session.get(JSON_URL, timeout=timeout)
    resp.raise_for_status()
    data = resp.json()

    updated_at = str(data.get("updatedAt") or "")[:10]
    default_scope = data.get("defaultResultDatasetScope") or "full"
    results = data.get("results") or []

    rows = []
    for r in results:
        if not isinstance(r, dict):
            continue
        if default_scope and r.get("datasetScope") and r.get("datasetScope") != default_scope:
            continue
        model = str(r.get("model") or "").strip()
        reasoning = str(r.get("reasoning") or "").strip()
        if reasoning and reasoning.lower() not in model.lower():
            model = f"{model} ({reasoning})"
        score = parse_float(r.get("binaryAccuracy"))
        if not model or score is None:
            continue
        org = str(r.get("modelFamily") or "").strip()
        extra = {}
        ps = parse_float(r.get("partialScore"))
        if ps is not None:
            extra["partial_score"] = round(ps, 1)
        if r.get("stepBudget"):
            extra["step_budget"] = r["stepBudget"]
        rows.append((model, org, score, extra))

    # Dedupe by model keeping highest binaryAccuracy
    best: dict[str, tuple[str, str, float, dict]] = {}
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
            extra=ex,
        )
        for idx, (m, o, s, ex) in enumerate(sorted_rows[:30], start=1)
    ]

    return [
        BoardResult(
            id="osworld_2",
            name="OSWorld 2.0 (Binary Accuracy)",
            category="coding_agent",
            source_url="https://osworld-v2.xlang.ai/",
            metric="Success Rate (%)",
            higher_is_better=True,
            updated_at=updated_at,
            fetched_at=now_iso(),
            total_models=len(sorted_rows),
            entries=entries,
        )
    ]
