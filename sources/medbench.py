"""MedBench (Shanghai AI Lab / OpenCompass) medical LLM/VLM/Agent JSON API collector."""

from __future__ import annotations

from sources.base import BoardResult, ModelEntry, make_session, now_iso, parse_float

API_URL = "https://medbench.opencompass.org.cn/api/v1/base/evaluation/ranking"

TRACKS = [
    ("llm", "medbench_llm", "MedBench 医疗大模型 (LLM)"),
    ("vlm", "medbench_vlm", "MedBench 医疗多模态 (VLM)"),
    ("agent", "medbench_agent", "MedBench 医疗智能体 (Agent)"),
]


def collect(timeout: int = 25) -> list[BoardResult]:
    session = make_session()
    resp = session.get(API_URL, timeout=timeout)
    resp.raise_for_status()
    payload = resp.json()
    data = payload.get("data") or {}

    results: list[BoardResult] = []
    for key, board_id, name in TRACKS:
        items = data.get(key) or []
        rows = []
        for it in items:
            model = str(it.get("modelName") or "").strip()
            org = str(it.get("ownerName") or "").strip()
            score = parse_float(it.get("overallScore"))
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
        if entries:
            results.append(
                BoardResult(
                    id=board_id,
                    name=name,
                    category="chinese",
                    source_url="https://medbench.opencompass.org.cn/leaderboard",
                    metric="Overall Score",
                    higher_is_better=True,
                    updated_at="",
                    fetched_at=now_iso(),
                    total_models=len(rows),
                    entries=entries,
                )
            )
    if not results:
        raise RuntimeError("MedBench API returned no ranking entries")
    return results
