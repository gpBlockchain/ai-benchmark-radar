#!/usr/bin/env python3
"""Orchestrate all enabled benchmark collectors with per-source isolation."""

from __future__ import annotations

import concurrent.futures
import importlib
import json
from pathlib import Path
import sys
import time
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from sources.base import current_week_id, now_iso  # noqa: E402

DATA_DIR = ROOT / "data"
HISTORY_DIR = DATA_DIR / "history"
REGISTRY_PATH = ROOT / "sources" / "registry.yaml"


def _load_json(path: Path) -> dict:
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def _run_collector(entry: dict) -> tuple[str, list[dict] | None, str | None, float]:
    cid = entry["id"]
    mod_name = entry["module"]
    timeout = int(entry.get("timeout", 30))
    t0 = time.monotonic()
    try:
        mod = importlib.import_module(mod_name)
        boards = mod.collect(timeout=timeout)
        elapsed = round(time.monotonic() - t0, 2)
        return cid, [b.to_dict() for b in boards], None, elapsed
    except Exception as exc:
        elapsed = round(time.monotonic() - t0, 2)
        return cid, None, f"{type(exc).__name__}: {exc}", elapsed


def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    HISTORY_DIR.mkdir(parents=True, exist_ok=True)

    registry = yaml.safe_load(REGISTRY_PATH.read_text(encoding="utf-8"))
    prev_latest = _load_json(DATA_DIR / "latest.json")
    prev_status = _load_json(DATA_DIR / "status.json")
    prev_boards = prev_latest.get("boards", {}) if isinstance(prev_latest, dict) else {}
    prev_source_boards = (
        prev_status.get("source_board_ids", {}) if isinstance(prev_status, dict) else {}
    )

    enabled = [c for c in registry.get("collectors", []) if c.get("enabled", True)]
    boards_out: dict[str, dict] = {}
    source_board_ids: dict[str, list[str]] = {}
    status_collectors: dict[str, dict] = {}

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        futs = {pool.submit(_run_collector, c): c for c in enabled}
        for fut in concurrent.futures.as_completed(futs):
            cid, results, err, elapsed = fut.result()
            if err is None and results:
                ids = []
                for b in results:
                    boards_out[b["id"]] = b
                    ids.append(b["id"])
                source_board_ids[cid] = ids
                status_collectors[cid] = {
                    "status": "ok",
                    "boards": len(results),
                    "board_ids": ids,
                    "models_stored": sum(len(b["entries"]) for b in results),
                    "duration_s": elapsed,
                    "last_success_at": now_iso(),
                    "error": None,
                }
                print(f"[OK]   {cid:16s} -> {len(results):2d} board(s) in {elapsed:.1f}s")
            else:
                preserved = []
                for old_id in prev_source_boards.get(cid, []):
                    if old_id in prev_boards:
                        stale_board = dict(prev_boards[old_id])
                        stale_board["stale"] = True
                        boards_out[old_id] = stale_board
                        preserved.append(old_id)
                source_board_ids[cid] = preserved
                prev_ok = (prev_status.get("collectors", {}).get(cid) or {}).get("last_success_at")
                status_collectors[cid] = {
                    "status": "error",
                    "boards": len(preserved),
                    "board_ids": preserved,
                    "models_stored": sum(len(boards_out[i]["entries"]) for i in preserved),
                    "duration_s": elapsed,
                    "last_success_at": prev_ok,
                    "error": err or "Empty result",
                }
                print(f"[ERR]  {cid:16s} -> {err} (preserved {len(preserved)} stale board(s))")

    news_cfg = registry.get("news") or {}
    news_items: list[dict] = []
    news_status: dict = {"status": "skipped", "count": 0, "duration_s": 0.0, "error": None}
    if news_cfg.get("enabled", True):
        t0 = time.monotonic()
        try:
            nmod = importlib.import_module(news_cfg["module"])
            items = nmod.collect(timeout=int(news_cfg.get("timeout", 45)))
            news_items = [x.to_dict() for x in items]
            news_status = {
                "status": "ok",
                "count": len(news_items),
                "duration_s": round(time.monotonic() - t0, 2),
                "last_success_at": now_iso(),
                "error": None,
            }
            print(f"[OK]   {'news_rss':16s} -> {len(news_items):2d} item(s) in {news_status['duration_s']:.1f}s")
        except Exception as exc:
            news_items = prev_latest.get("news", []) if isinstance(prev_latest, dict) else []
            news_status = {
                "status": "error",
                "count": len(news_items),
                "duration_s": round(time.monotonic() - t0, 2),
                "error": f"{type(exc).__name__}: {exc}",
            }
            print(f"[ERR]  {'news_rss':16s} -> {exc}")

    week_id = current_week_id()
    generated_at = now_iso()

    latest_payload = {
        "schema_version": "1.0",
        "generated_at": generated_at,
        "week_id": week_id,
        "boards": dict(sorted(boards_out.items())),
        "news": news_items,
    }

    ok_count = sum(1 for v in status_collectors.values() if v["status"] == "ok")
    err_count = sum(1 for v in status_collectors.values() if v["status"] != "ok")
    status_payload = {
        "generated_at": generated_at,
        "week_id": week_id,
        "summary": {
            "collectors_ok": ok_count,
            "collectors_error": err_count,
            "total_boards": len(boards_out),
            "stale_boards": sum(1 for b in boards_out.values() if b.get("stale")),
            "total_models_tracked": sum(int(b.get("total_models") or len(b.get("entries", []))) for b in boards_out.values()),
            "news_items": len(news_items),
        },
        "source_board_ids": source_board_ids,
        "collectors": dict(sorted(status_collectors.items())),
        "news": news_status,
    }

    (DATA_DIR / "latest.json").write_text(
        json.dumps(latest_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (HISTORY_DIR / f"{week_id}.json").write_text(
        json.dumps(latest_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    (DATA_DIR / "status.json").write_text(
        json.dumps(status_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(
        f"\nDone: {ok_count}/{len(enabled)} collectors ok, "
        f"{len(boards_out)} boards, {len(news_items)} news items -> {week_id}"
    )
    return 0 if ok_count > 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
