"""Terminal-Bench 4.1 collector via Harbor Hub leaderboard-read JSON API."""

from __future__ import annotations

from sources.base import BoardResult, ModelEntry, make_session, now_iso, parse_float

API_URL = "https://ofhuhcpkvzjlejydnvyd.supabase.co/functions/v1/leaderboard-read"
PACKAGE = "terminal-bench/terminal-bench"
BOARD_NAME = "4-1-0"


def collect(timeout: int = 30) -> list[BoardResult]:
    session = make_session()
    resp = session.post(
        API_URL,
        json={"package": PACKAGE, "name": BOARD_NAME},
        headers={"Content-Type": "application/json"},
        timeout=timeout,
    )
    resp.raise_for_status()
    payload = resp.json()

    if isinstance(payload, list):
        items = payload
        updated_at = ""
    elif isinstance(payload, dict):
        items = payload.get("entries") or payload.get("rows") or payload.get("data") or payload.get("results") or []
        updated_at = str(payload.get("updated_at") or payload.get("updatedAt") or "")[:10]
    else:
        raise ValueError(f"Unexpected Terminal-Bench payload type: {type(payload)}")

    rows = []
    for item in items:
        if not isinstance(item, dict):
            continue
        meta = item.get("metadata") or item
        metrics = item.get("metrics") or item

        model_disp = meta.get("model_display")
        if isinstance(model_disp, dict):
            model = str(model_disp.get("label") or "").strip()
        else:
            model = str(meta.get("model") or meta.get("model_name") or item.get("model") or "").strip()
        effort = str(meta.get("reasoning_effort") or "").strip()
        if effort and effort.lower() not in ("none", "") and effort.lower() not in model.lower():
            model = f"{model} ({effort})"

        agent_disp = meta.get("agent_display")
        if isinstance(agent_disp, dict):
            agent = str(agent_disp.get("label") or "").strip()
        else:
            agent = str(meta.get("agent") or meta.get("agent_name") or "").strip()

        acc = parse_float(metrics.get("accuracy") or metrics.get("resolution_rate") or metrics.get("score"))
        if not model or acc is None:
            continue

        org = str(meta.get("model_org") or meta.get("organization") or "").strip()
        dt = str(item.get("created_at") or item.get("updated_at") or meta.get("date") or "")[:10]
        if dt and dt > updated_at:
            updated_at = dt
        extra = {}
        if agent:
            extra["agent"] = agent
        rows.append((model, org, acc, extra))

    # Only scale if the whole dataset is in 0..1 ratio format
    if rows and max(r[2] for r in rows) <= 1.05:
        rows = [(m, o, s * 100.0, ex) for m, o, s, ex in rows]

    rows.sort(key=lambda x: x[2], reverse=True)
    seen: set[tuple[str, str]] = set()
    deduped = []
    for m, o, s, ex in rows:
        key = (m, ex.get("agent", ""))
        if key in seen:
            continue
        seen.add(key)
        deduped.append((m, o, s, ex))

    entries = [
        ModelEntry(
            rank=idx,
            model=m,
            organization=o,
            score=s,
            score_display=f"{s:.1f}%",
            extra=ex,
        )
        for idx, (m, o, s, ex) in enumerate(deduped[:30], start=1)
    ]

    return [
        BoardResult(
            id="terminal_bench_4_1",
            name="Terminal-Bench 4.1",
            category="coding_agent",
            source_url="https://www.tbench.ai/leaderboard/terminal-bench/4.1",
            metric="Accuracy (%)",
            higher_is_better=True,
            updated_at=updated_at,
            fetched_at=now_iso(),
            total_models=len(deduped),
            entries=entries,
        )
    ]
