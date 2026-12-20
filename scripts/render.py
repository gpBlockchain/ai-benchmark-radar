#!/usr/bin/env python3
"""Render README.md and reports/YYYY-Www.md from collected benchmark data."""

from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

DATA_DIR = ROOT / "data"
REPORTS_DIR = ROOT / "reports"

CATEGORY_ORDER = [
    ("general", "1. 综合能力与人类偏好 (General & Human Preference)"),
    ("coding_agent", "2. 代码、终端与 Agent (Coding, Terminal & Agents)"),
    ("reasoning_math", "3. 前沿推理与数学 (Frontier Reasoning & Math)"),
    ("safety_hallucination", "4. 事实性、搜索与幻觉 (Factuality, Search & Hallucination)"),
    ("multimodal", "5. 多模态：视觉 / 生图 / 视频 (Multimodal)"),
    ("chinese", "6. 中文与国内评测 (Chinese & Domestic)"),
    ("domain", "7. 领域专项：医疗 / 法律 / 金融 / 科研 / 预测 (Domain Specialists)"),
]

BT = chr(96)


def _esc(text: str) -> str:
    return str(text or "").replace("|", "\\|").replace("\n", " ").strip()


def _board_table(board: dict, top_n: int = 5) -> list[str]:
    stale_tag = " *(stale — using prior snapshot)*" if board.get("stale") else ""
    upd = f" · Updated {BT}{board['updated_at']}{BT}" if board.get("updated_at") else ""
    total = board.get("total_models") or len(board.get("entries", []))
    lines = [
        f"#### [{board['name']}]({board['source_url']}){stale_tag}",
        f"> Metric: {BT}{board['metric']}{BT} · Models tracked: {BT}{total}{BT}{upd}",
        "",
        f"| Rank | Model | Org | {board['metric']} |",
        "|---:|---|---|---:|",
    ]
    for e in board.get("entries", [])[:top_n]:
        org = _esc(e.get("organization") or "—")
        lines.append(f"| {e['rank']} | {_esc(e['model'])} | {org} | {e['score_display']} |")
    lines.append("")
    return lines


def render_weekly_report(latest: dict, diff: dict, status: dict) -> str:
    week_id = latest.get("week_id", "")
    gen_at = latest.get("generated_at", "")
    summary = status.get("summary", {})

    lines = [
        f"# AI Benchmark Radar — Weekly Report ({week_id})",
        "",
        f"- **Generated (Asia/Shanghai, UTC+8)**: {BT}{gen_at}{BT}",
        f"- **Active Boards**: {BT}{summary.get('total_boards', len(latest.get('boards', {})))}{BT} "
        f"(Collectors OK: {BT}{summary.get('collectors_ok', 0)}{BT}, Errors: {BT}{summary.get('collectors_error', 0)}{BT})",
        f"- **Total Models Tracked (across boards)**: {BT}{summary.get('total_models_tracked', 0)}{BT}",
        "",
    ]

    lines.append("## Weekly Highlights")
    lines.append("")
    if diff.get("is_baseline"):
        lines.append(f"Baseline snapshot for **{week_id}**. Next weekly run will compute rank deltas and new Top-5 entrants automatically.")
    elif diff.get("highlights"):
        lines.append(f"Compared against {BT}{diff.get('previous_week_id')}{BT}:")
        lines.append("")
        for h in diff["highlights"]:
            lines.append(f"- **{h['board_name']}**: {h['detail']}")
    else:
        lines.append(f"Compared against {BT}{diff.get('previous_week_id')}{BT}: no Top-5 leadership or entrant changes detected.")
    lines.append("")

    boards = latest.get("boards", {})
    lines.append("## Top-10 Snapshots by Category")
    lines.append("")
    for cat_key, cat_title in CATEGORY_ORDER:
        cat_boards = [b for b in boards.values() if b.get("category") == cat_key]
        if not cat_boards:
            continue
        lines.append(f"### {cat_title}")
        lines.append("")
        for b in cat_boards:
            lines.extend(_board_table(b, top_n=10))

    news = latest.get("news", [])
    if news:
        lines.append("## Recent Benchmark & Evaluation News")
        lines.append("")
        for item in news[:20]:
            dt = (item.get("published_at") or "")[:10]
            lines.append(f"- {BT}{dt}{BT} **[{item['source']}]** [{_esc(item['title'])}]({item['url']})")
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def render_readme(latest: dict, diff: dict, status: dict) -> str:
    week_id = latest.get("week_id", "")
    gen_at = latest.get("generated_at", "")
    summary = status.get("summary", {})
    boards = latest.get("boards", {})

    lines = [
        "# AI Benchmark Radar",
        "",
        f"自动化追踪全球主流与细分 AI 模型评测榜单及评测动态，每周一北京时间 {BT}09:00{BT}（UTC+8）通过 GitHub Actions 自动刷新。",
        "",
        f"- **最新快照**：{BT}{week_id}{BT} · 更新时间：{BT}{gen_at}{BT} (Asia/Shanghai, UTC+8)",
        f"- **已接入活跃榜单**：{BT}{summary.get('total_boards', len(boards))}{BT} 个（累计追踪 {BT}{summary.get('total_models_tracked', 0)}{BT} 条模型评测记录）",
        f"- **采集状态**：{BT}{summary.get('collectors_ok', 0)}{BT} 个采集器正常 / {BT}{summary.get('collectors_error', 0)}{BT} 个异常（失败源自动保留上期快照并标 {BT}stale{BT}）",
        f"- **周报归档**：[{BT}reports/{week_id}.md{BT}](reports/{week_id}.md) · **全网评测源调研目录**：[{BT}CATALOG.md{BT}](CATALOG.md)",
        "",
    ]

    if not diff.get("is_baseline") and diff.get("highlights"):
        lines.append(f"## 本周变动亮点 ({BT}{week_id}{BT} vs {BT}{diff.get('previous_week_id')}{BT})")
        lines.append("")
        for h in diff["highlights"][:10]:
            lines.append(f"- **{h['board_name']}**：{h['detail']}")
        lines.append("")

    lines.append("## 榜单总览（Top 5）")
    lines.append("")
    for cat_key, cat_title in CATEGORY_ORDER:
        cat_boards = [b for b in boards.values() if b.get("category") == cat_key]
        if not cat_boards:
            continue
        lines.append(f"### {cat_title}")
        lines.append("")
        for b in cat_boards:
            lines.extend(_board_table(b, top_n=5))

    news = latest.get("news", [])
    if news:
        lines.append("## 近期评测动态（RSS/Atom）")
        lines.append("")
        for item in news[:15]:
            dt = (item.get("published_at") or "")[:10]
            lines.append(f"- {BT}{dt}{BT} **[{item['source']}]** [{_esc(item['title'])}]({item['url']})")
        lines.append("")

    lines.extend([
        "## 数据源运行状态",
        "",
        "| Collector | Status | Boards | Duration | Notes |",
        "|---|---|---:|---:|---|",
    ])
    for cid, st in status.get("collectors", {}).items():
        badge = "OK" if st["status"] == "ok" else "ERROR"
        note = _esc(st.get("error") or "—")
        lines.append(f"| {BT}{cid}{BT} | {badge} | {st.get('boards', 0)} | {st.get('duration_s', 0):.1f}s | {note} |")

    nst = status.get("news", {})
    if nst:
        nbadge = "OK" if nst.get("status") == "ok" else nst.get("status", "—").upper()
        lines.append(f"| {BT}news_rss{BT} | {nbadge} | {nst.get('count', 0)} items | {nst.get('duration_s', 0):.1f}s | {_esc(nst.get('error') or '—')} |")

    fence = BT * 3
    lines.extend([
        "",
        "## 本地运行",
        "",
        f"{fence}bash",
        "pip install -r requirements.txt",
        "python scripts/collect.py",
        "python scripts/diff_weekly.py",
        "python scripts/render.py",
        "pytest -q",
        fence,
        "",
        f"可选环境变量：{BT}AA_API_KEY{BT}（配置后 Artificial Analysis 优先走官方 Data API，否则自动降级解析官方 SSR 表格）。",
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    latest = json.loads((DATA_DIR / "latest.json").read_text(encoding="utf-8"))
    status = json.loads((DATA_DIR / "status.json").read_text(encoding="utf-8"))
    diff_path = DATA_DIR / "weekly_diff.json"
    diff = (
        json.loads(diff_path.read_text(encoding="utf-8"))
        if diff_path.exists()
        else {"is_baseline": True, "highlights": []}
    )

    week_id = latest.get("week_id", "latest")
    report_md = render_weekly_report(latest, diff, status)
    readme_md = render_readme(latest, diff, status)

    (REPORTS_DIR / f"{week_id}.md").write_text(report_md, encoding="utf-8")
    (ROOT / "README.md").write_text(readme_md, encoding="utf-8")
    print(f"Rendered README.md and reports/{week_id}.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
