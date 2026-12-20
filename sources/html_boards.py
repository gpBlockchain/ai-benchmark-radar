"""Clean SSR HTML, JS-embedded, and GitHub Markdown leaderboard collectors.

Covers:
- Artificial Analysis Intelligence Index (optional AA_API_KEY + HTML fallback)
- Vals AI (Vals Index, Legal Index, Finance Index, Science Index)
- MathArena
- ARC Prize (ARC-AGI-1 / ARC-AGI-2 / ARC-AGI-3)
- LAC-Bench (Chinese Legal Agent)
- ReLE Chinese LLM Benchmark (GitHub README Markdown)
"""

from __future__ import annotations

import os
import re
from bs4 import BeautifulSoup

from sources.base import BoardResult, ModelEntry, make_session, now_iso, parse_float


def _collect_artificial_analysis(session, timeout: int) -> BoardResult:
    api_key = os.environ.get("AA_API_KEY", "").strip()
    if api_key:
        resp = session.get(
            "https://artificialanalysis.ai/api/v2/data/llms/models",
            headers={"x-api-key": api_key},
            timeout=timeout,
        )
        if resp.ok:
            data = resp.json().get("data") or []
            rows = []
            for m in data:
                name = str(m.get("name") or "").strip()
                org = str((m.get("model_creator") or {}).get("name") or "").strip()
                ev = m.get("evaluations") or {}
                idx_score = parse_float(ev.get("artificial_analysis_intelligence_index"))
                if name and idx_score is not None:
                    rows.append((name, org, idx_score))
            if rows:
                rows.sort(key=lambda x: x[2], reverse=True)
                return BoardResult(
                    id="artificial_analysis_intelligence",
                    name="Artificial Analysis Intelligence Index",
                    category="general",
                    source_url="https://artificialanalysis.ai/leaderboards/models",
                    metric="Intelligence Index",
                    higher_is_better=True,
                    fetched_at=now_iso(),
                    total_models=len(rows),
                    entries=[
                        ModelEntry(rank=i, model=n, organization=o, score=s, score_display=f"{s:.1f}")
                        for i, (n, o, s) in enumerate(rows[:30], start=1)
                    ],
                )

    resp = session.get("https://artificialanalysis.ai/leaderboards/models", timeout=timeout)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "lxml")
    table = soup.find("table")
    if not table:
        raise ValueError("Artificial Analysis HTML table not found")

    rows = []
    for tr in table.find_all("tr"):
        cells = [td.get_text(" ", strip=True) for td in tr.find_all("td")]
        if len(cells) < 2:
            continue
        model = cells[0].strip()
        score = parse_float(cells[1])
        if not model or score is None:
            continue
        extra = {}
        if len(cells) > 2 and cells[2]:
            extra["cost"] = cells[2]
        rows.append((model, score, extra))

    rows.sort(key=lambda x: x[1], reverse=True)
    return BoardResult(
        id="artificial_analysis_intelligence",
        name="Artificial Analysis Intelligence Index",
        category="general",
        source_url="https://artificialanalysis.ai/leaderboards/models",
        metric="Intelligence Index",
        higher_is_better=True,
        fetched_at=now_iso(),
        total_models=len(rows),
        entries=[
            ModelEntry(rank=i, model=m, score=s, score_display=f"{s:.1f}", extra=ex)
            for i, (m, s, ex) in enumerate(rows[:30], start=1)
        ],
    )


def _collect_vals_board(session, url: str, board_id: str, name: str, category: str, timeout: int) -> BoardResult:
    resp = session.get(url, timeout=timeout)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "lxml")
    table = soup.find("table")
    if not table:
        raise ValueError(f"Vals table not found at {url}")

    rows = []
    for tr in table.find_all("tr")[1:]:
        cells = [c.get_text(" ", strip=True) for c in tr.find_all(["th", "td"])]
        if len(cells) < 3:
            continue
        # Header is: Rank | Model | Accuracy | Cost / Test | ...
        if cells[0].lower() == "rank" or cells[1].lower() == "model":
            continue
        model = cells[1].strip()
        score = parse_float(cells[2])
        if not model or score is None:
            continue
        extra = {"cost": cells[3]} if len(cells) > 3 and cells[3] else {}
        rows.append((model, score, extra))

    rows.sort(key=lambda x: x[1], reverse=True)
    return BoardResult(
        id=board_id,
        name=name,
        category=category,
        source_url=url,
        metric="Accuracy (%)",
        higher_is_better=True,
        fetched_at=now_iso(),
        total_models=len(rows),
        entries=[
            ModelEntry(rank=i, model=m, score=s, score_display=f"{s:.2f}%", extra=ex)
            for i, (m, s, ex) in enumerate(rows[:30], start=1)
        ],
    )


def _collect_matharena(session, timeout: int) -> BoardResult:
    url = "https://matharena.ai/models"
    resp = session.get(url, timeout=timeout)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "lxml")
    table = soup.find("table")
    if not table:
        raise ValueError("MathArena table not found")

    rows = []
    latest_date = ""
    for tr in table.find_all("tr"):
        cells = [td.get_text(" ", strip=True) for td in tr.find_all("td")]
        if len(cells) < 4:
            continue
        model = cells[1].strip()
        org = cells[2].strip()
        score = parse_float(cells[3])
        if not model or score is None:
            continue
        dt = cells[5].strip()[:10] if len(cells) > 5 else ""
        if dt and re.match(r"202\d-\d{2}-\d{2}", dt) and dt > latest_date:
            latest_date = dt
        rows.append((model, org, score))

    rows.sort(key=lambda x: x[2], reverse=True)
    return BoardResult(
        id="matharena",
        name="MathArena (Competition Math)",
        category="reasoning_math",
        source_url=url,
        metric="Expected Performance (%)",
        higher_is_better=True,
        updated_at=latest_date,
        fetched_at=now_iso(),
        total_models=len(rows),
        entries=[
            ModelEntry(rank=i, model=m, organization=o, score=s, score_display=f"{s:.1f}%")
            for i, (m, o, s) in enumerate(rows[:30], start=1)
        ],
    )


def _collect_arc_prize(session, timeout: int) -> BoardResult:
    url = "https://arcprize.org/leaderboard"
    resp = session.get(url, timeout=timeout)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "lxml")

    rows = []
    latest_date = ""
    human_labels = ("human panel", "avg. mturker", "stem grad")
    for tbl in soup.find_all("table")[1:]:
        cap = tbl.find("caption")
        model_name = cap.get_text(" ", strip=True) if cap else ""
        if not model_name or any(h in model_name.lower() for h in human_labels):
            continue
        best_v2 = None
        best_row_extra = {}
        for tr in tbl.find_all("tr")[1:]:
            cells = [td.get_text(" ", strip=True) for td in tr.find_all("td")]
            if len(cells) < 4:
                continue
            dt = cells[1].strip()[:10]
            if dt and re.match(r"202\d-\d{2}-\d{2}", dt) and dt > latest_date:
                latest_date = dt
            v1 = parse_float(cells[2])
            v2 = parse_float(cells[3])
            v3 = parse_float(cells[4]) if len(cells) > 4 else None
            if v2 is not None and (best_v2 is None or v2 > best_v2):
                best_v2 = v2
                best_row_extra = {}
                if v1 is not None:
                    best_row_extra["arc_agi_1"] = f"{v1:.1f}%"
                if v3 is not None:
                    best_row_extra["arc_agi_3"] = f"{v3:.1f}%"
        if best_v2 is not None:
            rows.append((model_name, best_v2, best_row_extra))

    best_map: dict[str, tuple[str, float, dict]] = {}
    for item in rows:
        if item[0] not in best_map or item[1] > best_map[item[0]][1]:
            best_map[item[0]] = item

    sorted_rows = sorted(best_map.values(), key=lambda x: x[1], reverse=True)
    return BoardResult(
        id="arc_prize_v2",
        name="ARC Prize (ARC-AGI-2)",
        category="reasoning_math",
        source_url=url,
        metric="ARC-AGI-2 (%)",
        higher_is_better=True,
        updated_at=latest_date,
        fetched_at=now_iso(),
        total_models=len(sorted_rows),
        entries=[
            ModelEntry(rank=i, model=m, score=s, score_display=f"{s:.1f}%", extra=ex)
            for i, (m, s, ex) in enumerate(sorted_rows[:30], start=1)
        ],
    )


def _collect_lac_bench(session, timeout: int) -> BoardResult:
    url = "https://lac-bench.org.cn/leaderboard.html"
    resp = session.get(url, timeout=timeout)
    resp.raise_for_status()
    resp.encoding = "utf-8"

    m = re.search(r"const\s+modelMetrics\s*=\s*(\[.*?\]);", resp.text, re.S)
    if not m:
        raise ValueError("LAC-Bench modelMetrics JS array not found")

    rows = []
    for obj in re.findall(r"\{[^{}]+\}", m.group(1)):
        nm = re.search(r'name\s*:\s*["\']([^"\']+)["\']', obj)
        ov = re.search(r"overall\s*:\s*([0-9.]+)", obj)
        if not nm or not ov:
            continue
        score = parse_float(ov.group(1))
        if score is None:
            continue
        rows.append((nm.group(1).strip(), score))

    rows.sort(key=lambda x: x[1], reverse=True)
    return BoardResult(
        id="lac_bench",
        name="LAC-Bench 中国法律实务 Agent",
        category="chinese",
        source_url=url,
        metric="Overall CSR",
        higher_is_better=True,
        fetched_at=now_iso(),
        total_models=len(rows),
        entries=[
            ModelEntry(rank=i, model=name, score=s, score_display=f"{s:.1f}")
            for i, (name, s) in enumerate(rows[:30], start=1)
        ],
    )


def _collect_rele_chinese(session, timeout: int) -> BoardResult:
    url = "https://raw.githubusercontent.com/jeinlee1991/chinese-llm-benchmark/main/README.md"
    resp = session.get(url, timeout=timeout)
    resp.raise_for_status()
    lines = resp.text.splitlines()

    rows = []
    in_table = False
    for line in lines:
        s = line.strip()
        if s.startswith("|") and "大模型" in s and "ReLE" in s:
            in_table = True
            continue
        if in_table:
            if not s.startswith("|"):
                if rows:
                    break
                continue
            if re.match(r"^\|[-:| ]+\|$", s):
                continue
            cells = [c.strip() for c in s.strip("|").split("|")]
            if len(cells) < 2:
                continue
            model = re.sub(r"[*_\x60]", "", cells[0]).strip()
            score = parse_float(cells[1])
            if not model or score is None:
                continue
            rows.append((model, score))

    rows.sort(key=lambda x: x[1], reverse=True)
    return BoardResult(
        id="rele_chinese",
        name="ReLE 中文大模型评测",
        category="chinese",
        source_url="https://github.com/jeinlee1991/chinese-llm-benchmark",
        metric="ReLE 中文分",
        higher_is_better=True,
        fetched_at=now_iso(),
        total_models=len(rows),
        entries=[
            ModelEntry(rank=i, model=m, score=sc, score_display=f"{sc:.1f}")
            for i, (m, sc) in enumerate(rows[:30], start=1)
        ],
    )


def collect(timeout: int = 60) -> list[BoardResult]:
    session = make_session()
    tasks = [
        lambda: _collect_artificial_analysis(session, timeout),
        lambda: _collect_vals_board(session, "https://www.vals.ai/benchmarks/vals_index", "vals_index", "Vals Index (GDP-Weighted)", "general", timeout),
        lambda: _collect_vals_board(session, "https://www.vals.ai/benchmarks/legal_index", "vals_legal", "Vals Legal Index", "domain", timeout),
        lambda: _collect_vals_board(session, "https://www.vals.ai/benchmarks/finance_index", "vals_finance", "Vals Finance Index", "domain", timeout),
        lambda: _collect_vals_board(session, "https://www.vals.ai/benchmarks/science_index", "vals_science", "Vals Science Index", "domain", timeout),
        lambda: _collect_matharena(session, timeout),
        lambda: _collect_arc_prize(session, timeout),
        lambda: _collect_lac_bench(session, timeout),
        lambda: _collect_rele_chinese(session, timeout),
    ]

    results: list[BoardResult] = []
    errors: list[str] = []
    for fn in tasks:
        try:
            board = fn()
            if board.entries:
                results.append(board)
        except Exception as exc:
            errors.append(str(exc))

    if not results:
        raise RuntimeError(f"All HTML boards failed: {errors}")
    return results
