"""Benchmark & AI evaluation RSS/Atom news collector."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
import re
import feedparser

from sources.base import NewsItem, SHANGHAI_TZ, make_session, now_shanghai

FEEDS = [
    ("Epoch AI", "https://epoch.ai/atom.xml", False),
    ("ARC Prize", "https://arcprize.org/feed.xml", False),
    ("METR", "https://metr.org/feed.xml", False),
    ("Vals AI", "https://www.vals.ai/blogs/rss.xml", False),
    ("MLCommons", "https://mlcommons.org/feed/", False),
    ("OpenAI", "https://openai.com/news/rss.xml", True),
    ("Google DeepMind", "https://deepmind.google/blog/rss.xml", True),
    ("HuggingFace Blog", "https://huggingface.co/blog/feed.xml", True),
    ("Hamel Husain", "https://hamel.dev/index.xml", True),
    ("Interconnects", "https://www.interconnects.ai/feed", True),
    ("Latent Space", "https://www.latent.space/feed", True),
    ("Simon Willison", "https://simonwillison.net/atom/everything/", True),
    ("量子位", "https://www.qbitai.com/feed", True),
]

KEYWORDS = re.compile(
    r"(benchmark|eval|leaderboard|arena|score|ranking|frontiermath|arc-agi|swe-bench|gpqa|hle|osworld|terminal-bench|评测|榜单|基准|跑分|排行)",
    re.I,
)


def _entry_dt(entry) -> datetime | None:
    st = entry.get("published_parsed") or entry.get("updated_parsed")
    if not st:
        return None
    try:
        return datetime(*st[:6], tzinfo=timezone.utc).astimezone(SHANGHAI_TZ)
    except Exception:
        return None


def _clean_html(text: str) -> str:
    s = re.sub(r"<[^>]+>", " ", text or "")
    s = re.sub(r"\s+", " ", s).strip()
    return s[:220]


def collect(timeout: int = 45, days: int = 21) -> list[NewsItem]:
    session = make_session()
    cutoff = now_shanghai() - timedelta(days=days)
    items: list[NewsItem] = []
    seen_urls: set[str] = set()

    for source_name, feed_url, filter_kw in FEEDS:
        try:
            resp = session.get(feed_url, timeout=min(timeout, 15))
            if not resp.ok:
                continue
            parsed = feedparser.parse(resp.content)
        except Exception:
            continue

        for entry in parsed.entries[:25]:
            title = str(entry.get("title") or "").strip()
            link = str(entry.get("link") or "").strip()
            if not title or not link or link in seen_urls:
                continue
            dt = _entry_dt(entry)
            if dt and dt < cutoff:
                continue
            summary = _clean_html(str(entry.get("summary") or ""))
            if filter_kw and not KEYWORDS.search(f"{title} {summary}"):
                continue
            seen_urls.add(link)
            items.append(
                NewsItem(
                    source=source_name,
                    title=title,
                    url=link,
                    published_at=dt.isoformat(timespec="seconds") if dt else "",
                    summary=summary,
                )
            )

    items.sort(key=lambda x: x.published_at or "", reverse=True)
    return items[:40]
