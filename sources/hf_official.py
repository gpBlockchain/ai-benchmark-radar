"""HuggingFace Official Benchmark Leaderboards API collector."""

from __future__ import annotations

from sources.base import BoardResult, ModelEntry, make_session, now_iso, parse_float

TARGETS = [
    (
        "agents-last-exam/agents-last-exam",
        "hf_agents_last_exam",
        "Agents' Last Exam (HF Official)",
        "coding_agent",
        "Score (%)",
        "https://agents-last-exam.org/leaderboard",
    ),
    (
        "vals-ai/finance_agent",
        "hf_vals_finance_agent",
        "Vals Finance Agent (HF Official)",
        "domain",
        "Accuracy (%)",
        "https://www.vals.ai/benchmarks/fabv2-1",
    ),
]


def collect(timeout: int = 35) -> list[BoardResult]:
    session = make_session()
    results: list[BoardResult] = []
    for ds_id, board_id, name, category, metric, source_url in TARGETS:
        url = f"https://huggingface.co/api/datasets/{ds_id}/leaderboard"
        resp = session.get(url, timeout=timeout)
        if not resp.ok:
            continue
        items = resp.json()
        if not isinstance(items, list):
            continue
        rows = []
        for it in items:
            if not isinstance(it, dict):
                continue
            model = str(it.get("modelId") or "").strip()
            val = parse_float(it.get("value"))
            if not model or val is None:
                continue
            org = model.split("/")[0] if "/" in model else ""
            rows.append((model, org, val))
        if not rows:
            continue
        if max(r[2] for r in rows) <= 1.05:
            rows = [(m, o, s * 100.0) for m, o, s in rows]
        rows.sort(key=lambda x: x[2], reverse=True)
        entries = [
            ModelEntry(
                rank=idx,
                model=m,
                organization=o,
                score=s,
                score_display=f"{s:.1f}%",
            )
            for idx, (m, o, s) in enumerate(rows[:30], start=1)
        ]
        results.append(
            BoardResult(
                id=board_id,
                name=name,
                category=category,
                source_url=source_url,
                metric=metric,
                higher_is_better=True,
                updated_at="",
                fetched_at=now_iso(),
                total_models=len(rows),
                entries=entries,
            )
        )
    if not results:
        raise RuntimeError("No HuggingFace official leaderboards collected")
    return results
