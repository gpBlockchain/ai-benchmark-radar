"""Unit tests for parsers, weekly diff, and collected data schema."""

from __future__ import annotations

import json
from pathlib import Path

from sources.base import parse_float
from sources.livebench import parse_livebench_csv
from sources.simplebench import parse_simplebench_js
from sources.forecastbench import parse_forecastbench_js
from scripts.diff_weekly import compute_diff

ROOT = Path(__file__).resolve().parent.parent


def test_parse_float_variants():
    assert parse_float("71.74%") == 71.74
    assert parse_float("97.7% ±2.6%") == 97.7
    assert parse_float("$19.70") == 19.7
    assert parse_float("1,545.2") == 1545.2
    assert parse_float("—") is None
    assert parse_float(None) is None


def test_parse_livebench_csv():
    csv_text = "model,reasoning,coding\nModel-A,90.0,80.0\nModel-B,70.0,60.0\n"
    board = parse_livebench_csv(csv_text, "20261216")
    assert board.id == "livebench_2"
    assert board.updated_at == "2026-12-16"
    assert board.entries[0].model == "Model-A"
    assert board.entries[0].score == 85.0
    assert board.entries[1].rank == 2


def test_parse_simplebench_js():
    js = """const leaderboardData = [
      { rank: "-", model: "Highest Human Score*", score: "95.4%", organization: "", dateAdded: null },
      { rank: "1st", model: "Model-X", score: "91.2%", organization: "OrgX", dateAdded: "2026-12-10" },
      { rank: "2nd", model: "Model-Y", score: "88.0%", organization: "OrgY", dateAdded: "2026-11-05" }
    ];"""
    board = parse_simplebench_js(js)
    assert len(board.entries) == 2
    assert board.entries[0].model == "Model-X"
    assert board.entries[0].score == 91.2
    assert board.updated_at == "2026-12-10"


def test_parse_forecastbench_js():
    js = """window.initLeaderboard = function() {
      const data = [
        {'Rank': 1, 'Model Organization': 'LabA', 'Model': 'Forecaster-1', 'Overall': 68.5},
        {'Rank': 2, 'Model Organization': 'LabB', 'Model': 'Forecaster-2', 'Overall': 64.0}
      ];
    };"""
    board = parse_forecastbench_js(js)
    assert len(board.entries) == 2
    assert board.entries[0].model == "Forecaster-1"
    assert board.entries[0].score == 68.5


def test_compute_diff_detects_leader_change_and_new_entrant():
    prev = {
        "week_id": "2026-W50",
        "boards": {
            "b1": {
                "name": "Test Board",
                "entries": [
                    {"rank": 1, "model": "Alpha", "score": 80.0, "score_display": "80.0"},
                    {"rank": 2, "model": "Beta", "score": 75.0, "score_display": "75.0"},
                ],
            }
        },
    }
    cur = {
        "week_id": "2026-W51",
        "boards": {
            "b1": {
                "name": "Test Board",
                "entries": [
                    {"rank": 1, "model": "Gamma", "score": 85.0, "score_display": "85.0"},
                    {"rank": 2, "model": "Alpha", "score": 80.0, "score_display": "80.0"},
                ],
            }
        },
    }
    diff = compute_diff(cur, prev)
    assert not diff["is_baseline"]
    assert diff["board_changes"]["b1"]["leader_changed"] is True
    assert diff["board_changes"]["b1"]["new_entrants"][0]["model"] == "Gamma"


def test_latest_json_schema_if_present():
    latest_path = ROOT / "data" / "latest.json"
    if not latest_path.exists():
        return
    data = json.loads(latest_path.read_text(encoding="utf-8"))
    assert data["schema_version"] == "1.0"
    assert data["week_id"].startswith("202")
    assert len(data["boards"]) >= 10
    for bid, board in data["boards"].items():
        assert board["id"] == bid
        assert board["name"]
        assert board["source_url"].startswith("http")
        assert len(board["entries"]) > 0
        for e in board["entries"]:
            assert isinstance(e["rank"], int) and e["rank"] >= 1
            assert isinstance(e["model"], str) and e["model"]
            assert isinstance(e["score"], (int, float))
