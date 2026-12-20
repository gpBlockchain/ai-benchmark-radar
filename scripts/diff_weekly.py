#!/usr/bin/env python3
"""Compare current data/latest.json against the previous weekly snapshot."""

from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

DATA_DIR = ROOT / "data"
HISTORY_DIR = DATA_DIR / "history"


def compute_diff(current: dict, previous: dict | None) -> dict:
    week_id = current.get("week_id", "")
    prev_week = previous.get("week_id") if previous else None

    if not previous:
        return {
            "week_id": week_id,
            "previous_week_id": None,
            "is_baseline": True,
            "board_changes": {},
            "highlights": [],
        }

    cur_boards = current.get("boards", {})
    prev_boards = previous.get("boards", {})
    board_changes: dict[str, dict] = {}
    highlights: list[dict] = []

    for bid, board in cur_boards.items():
        if bid not in prev_boards:
            board_changes[bid] = {"status": "new_board", "new_top5": [e["model"] for e in board.get("entries", [])[:5]]}
            continue

        prev_entries = {e["model"]: e for e in prev_boards[bid].get("entries", [])}
        movers = []
        new_entrants = []
        leader_changed = False

        cur_list = board.get("entries", [])
        prev_list = prev_boards[bid].get("entries", [])
        if cur_list and prev_list and cur_list[0]["model"] != prev_list[0]["model"]:
            leader_changed = True
            highlights.append(
                {
                    "board_id": bid,
                    "board_name": board["name"],
                    "type": "new_leader",
                    "detail": f"New #1: {cur_list[0]['model']} ({cur_list[0]['score_display']}) replaces {prev_list[0]['model']}",
                }
            )

        for entry in cur_list[:10]:
            m = entry["model"]
            if m not in prev_entries:
                new_entrants.append({"rank": entry["rank"], "model": m, "score": entry["score_display"]})
                if entry["rank"] <= 5:
                    highlights.append(
                        {
                            "board_id": bid,
                            "board_name": board["name"],
                            "type": "new_top5",
                            "detail": f"New Top-5 (#{entry['rank']}): {m} ({entry['score_display']})",
                        }
                    )
            else:
                delta_rank = prev_entries[m]["rank"] - entry["rank"]
                delta_score = round(entry["score"] - prev_entries[m]["score"], 3)
                if delta_rank != 0 or abs(delta_score) >= 0.5:
                    movers.append(
                        {
                            "model": m,
                            "rank": entry["rank"],
                            "prev_rank": prev_entries[m]["rank"],
                            "rank_delta": delta_rank,
                            "score_delta": delta_score,
                            "score": entry["score_display"],
                        }
                    )

        if leader_changed or new_entrants or movers:
            board_changes[bid] = {
                "status": "changed",
                "leader_changed": leader_changed,
                "new_entrants": new_entrants,
                "movers": movers[:5],
            }

    return {
        "week_id": week_id,
        "previous_week_id": prev_week,
        "is_baseline": False,
        "board_changes": board_changes,
        "highlights": highlights[:20],
    }


def main() -> int:
    latest_path = DATA_DIR / "latest.json"
    if not latest_path.exists():
        print("data/latest.json not found; run scripts/collect.py first.")
        return 1

    current = json.loads(latest_path.read_text(encoding="utf-8"))
    week_id = current.get("week_id", "")

    hist_files = sorted(
        p for p in HISTORY_DIR.glob("*.json") if p.stem != week_id
    )
    previous = json.loads(hist_files[-1].read_text(encoding="utf-8")) if hist_files else None

    diff = compute_diff(current, previous)
    (DATA_DIR / "weekly_diff.json").write_text(
        json.dumps(diff, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    if diff["is_baseline"]:
        print(f"Baseline snapshot recorded for {week_id} (no previous week to diff).")
    else:
        print(
            f"Diffed {week_id} vs {diff['previous_week_id']}: "
            f"{len(diff['board_changes'])} board(s) changed, {len(diff['highlights'])} highlight(s)."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
