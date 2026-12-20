"""SuperCLUE Chinese general LLM leaderboard monthly xlsx collector."""

from __future__ import annotations

import io
import urllib.parse
import openpyxl

from sources.base import BoardResult, ModelEntry, make_session, now_iso, now_shanghai, parse_float

BASE_URL = "https://www.superclueai.com/data/generalboard/"


def _recent_months(count: int = 6) -> list[tuple[int, int]]:
    dt = now_shanghai()
    y, m = dt.year, dt.month
    out = []
    for _ in range(count):
        out.append((y, m))
        m -= 1
        if m == 0:
            m = 12
            y -= 1
    return out


def parse_superclue_xlsx(content: bytes, period_label: str) -> BoardResult:
    wb = openpyxl.load_workbook(io.BytesIO(content), data_only=True)
    ws = wb[wb.sheetnames[0]]
    all_rows = list(ws.iter_rows(values_only=True))
    if len(all_rows) < 2:
        raise ValueError("SuperCLUE xlsx has insufficient rows")

    headers = [str(c or "").strip() for c in all_rows[0]]
    model_idx = next((i for i, h in enumerate(headers) if "模型" in h), 1)
    org_idx = next((i for i, h in enumerate(headers) if "机构" in h), 2)
    score_idx = next((i for i, h in enumerate(headers) if "总分" in h), 6)

    rows = []
    for row in all_rows[1:]:
        if len(row) <= max(model_idx, score_idx):
            continue
        model = str(row[model_idx] or "").strip()
        score = parse_float(row[score_idx])
        if not model or score is None:
            continue
        org = str(row[org_idx] or "").strip() if org_idx < len(row) else ""
        rows.append((model, org, score))

    rows.sort(key=lambda x: x[2], reverse=True)
    entries = [
        ModelEntry(
            rank=idx,
            model=m,
            organization=o,
            score=s,
            score_display=f"{s:.2f}",
        )
        for idx, (m, o, s) in enumerate(rows[:30], start=1)
    ]

    return BoardResult(
        id="superclue_general",
        name=f"SuperCLUE 中文总榜 ({period_label})",
        category="chinese",
        source_url="https://www.superclueai.com/",
        metric="总分",
        higher_is_better=True,
        updated_at=period_label,
        fetched_at=now_iso(),
        total_models=len(rows),
        entries=entries,
    )


def collect(timeout: int = 30) -> list[BoardResult]:
    session = make_session()
    for y, m in _recent_months(8):
        fname = f"{y}年{m}月.xlsx"
        url = BASE_URL + urllib.parse.quote(fname)
        resp = session.get(url, timeout=timeout)
        if resp.ok and len(resp.content) > 2000:
            return [parse_superclue_xlsx(resp.content, f"{y}-{m:02d}")]
    raise RuntimeError("No recent SuperCLUE monthly xlsx found")
