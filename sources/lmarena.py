"""LMArena collector via official HuggingFace parquet dataset."""

from __future__ import annotations

import io
import pandas as pd

from sources.base import BoardResult, ModelEntry, make_session, now_iso

BASE_URL = "https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset/resolve/main"

TRACKS = [
    ("text", "lmarena_text", "LMArena Text (Overall)", "general", "https://arena.ai/leaderboard/text", "Elo"),
    ("webdev", "lmarena_webdev", "LMArena WebDev", "coding_agent", "https://arena.ai/leaderboard/code", "Elo"),
    ("agent", "lmarena_agent", "LMArena Agent", "coding_agent", "https://arena.ai/leaderboard/agent", "Score"),
    ("vision", "lmarena_vision", "LMArena Vision", "multimodal", "https://arena.ai/leaderboard/vision", "Elo"),
    ("search", "lmarena_search", "LMArena Search", "safety_hallucination", "https://arena.ai/leaderboard/search", "Elo"),
    ("text_to_image", "lmarena_t2i", "LMArena Text-to-Image", "multimodal", "https://arena.ai/leaderboard/text-to-image", "Elo"),
    ("text_to_video", "lmarena_t2v", "LMArena Text-to-Video", "multimodal", "https://arena.ai/leaderboard/text-to-video", "Elo"),
]


def _parse_parquet(
    df: pd.DataFrame, board_id: str, name: str, category: str, url: str, metric: str
) -> BoardResult:
    work = df.copy()
    if "category" in work.columns:
        if (work["category"] == "overall").any():
            work = work[work["category"] == "overall"]
        else:
            first_cat = work["category"].dropna().iloc[0] if not work["category"].dropna().empty else None
            if first_cat is not None:
                work = work[work["category"] == first_cat]

    updated_at = ""
    if "leaderboard_publish_date" in work.columns and not work["leaderboard_publish_date"].dropna().empty:
        updated_at = str(work["leaderboard_publish_date"].dropna().max())

    score_col = "rating" if "rating" in work.columns else ("score" if "score" in work.columns else None)
    if not score_col or "model_name" not in work.columns:
        raise ValueError(f"Unexpected LMArena parquet columns in {board_id}: {list(work.columns)}")

    work = work.dropna(subset=["model_name", score_col])
    work = work.sort_values(by=score_col, ascending=False).drop_duplicates(subset=["model_name"])
    total = len(work)

    entries: list[ModelEntry] = []
    for idx, row in enumerate(work.head(30).itertuples(index=False), start=1):
        val = float(getattr(row, score_col))
        org = str(getattr(row, "organization", "") or "")
        votes = getattr(row, "vote_count", None)
        if votes is None:
            votes = getattr(row, "observation_count", None)
        extra = {}
        if votes is not None and votes == votes:
            extra["votes"] = int(votes)
        entries.append(
            ModelEntry(
                rank=idx,
                model=str(row.model_name).strip(),
                organization=org,
                score=val,
                score_display=f"{val:.1f}" if abs(val) >= 10 else f"{val:.3f}",
                extra=extra,
            )
        )

    return BoardResult(
        id=board_id,
        name=name,
        category=category,
        source_url=url,
        metric=metric,
        higher_is_better=True,
        updated_at=updated_at,
        fetched_at=now_iso(),
        total_models=total,
        entries=entries,
    )


def collect(timeout: int = 60) -> list[BoardResult]:
    session = make_session()
    results: list[BoardResult] = []
    for folder, board_id, name, category, url, metric in TRACKS:
        try:
            parquet_url = f"{BASE_URL}/{folder}/latest-00000-of-00001.parquet"
            resp = session.get(parquet_url, timeout=timeout)
            if resp.status_code == 404:
                continue
            resp.raise_for_status()
            df = pd.read_parquet(io.BytesIO(resp.content))
            board = _parse_parquet(df, board_id, name, category, url, metric)
            if board.entries:
                results.append(board)
        except Exception:
            continue
    if not results:
        raise RuntimeError("No LMArena parquet tracks could be collected")
    return results
