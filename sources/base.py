"""Shared data structures and HTTP helpers for benchmark collectors."""

from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone, timedelta
from typing import Any
import re
import requests

SHANGHAI_TZ = timezone(timedelta(hours=8))

DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 "
        "ai-benchmark-radar/0.1"
    ),
    "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8",
}


def now_shanghai() -> datetime:
    return datetime.now(SHANGHAI_TZ)


def now_iso() -> str:
    return now_shanghai().isoformat(timespec="seconds")


def current_week_id(dt: datetime | None = None) -> str:
    d = dt or now_shanghai()
    iso = d.isocalendar()
    return f"{iso.year}-W{iso.week:02d}"


def make_session() -> requests.Session:
    session = requests.Session()
    session.headers.update(DEFAULT_HEADERS)
    return session


def parse_float(val: Any) -> float | None:
    if val is None:
        return None
    if isinstance(val, (int, float)):
        if val != val:  # NaN
            return None
        return float(val)
    s = str(val).strip()
    if not s or s in ("-", "—", "N/A", "n/a", "null", "None"):
        return None
    s = s.split("±")[0].strip()
    s = s.replace(",", "").replace("%", "").replace("$", "").strip()
    m = re.search(r"-?\d+(?:\.\d+)?", s)
    if not m:
        return None
    try:
        return float(m.group(0))
    except ValueError:
        return None


def fmt_score(score: float, unit: str = "") -> str:
    if unit == "%":
        return f"{score:.1f}%"
    if abs(score) >= 100:
        return f"{score:.1f}"
    return f"{score:.2f}"


@dataclass
class ModelEntry:
    rank: int
    model: str
    score: float
    score_display: str
    organization: str = ""
    extra: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        d = {
            "rank": self.rank,
            "model": self.model,
            "organization": self.organization,
            "score": round(self.score, 4),
            "score_display": self.score_display,
        }
        if self.extra:
            d["extra"] = self.extra
        return d


@dataclass
class BoardResult:
    id: str
    name: str
    category: str
    source_url: str
    metric: str
    higher_is_better: bool = True
    updated_at: str = ""
    fetched_at: str = field(default_factory=now_iso)
    stale: bool = False
    total_models: int = 0
    entries: list[ModelEntry] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "source_url": self.source_url,
            "metric": self.metric,
            "higher_is_better": self.higher_is_better,
            "updated_at": self.updated_at,
            "fetched_at": self.fetched_at,
            "stale": self.stale,
            "total_models": self.total_models or len(self.entries),
            "entries": [e.to_dict() for e in self.entries],
        }


@dataclass
class NewsItem:
    source: str
    title: str
    url: str
    published_at: str
    summary: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
