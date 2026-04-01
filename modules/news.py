import feedparser
import re
from datetime import datetime
from dateutil import parser as date_parser

FEED_URL = "https://news.google.com/rss?hl=en-US&gl=US&ceid=US:en"
FALLBACK_FEEDS = [
    "http://feeds.bbci.co.uk/news/rss.xml",
    "https://feeds.skynews.com/feeds/rss/world.xml",
]


def _clean_html(text: str) -> str:
    """Strip HTML tags from a string."""
    return re.sub(r"<[^>]+>", "", text or "").strip()


def _truncate(text: str, max_chars: int = 300) -> str:
    if len(text) <= max_chars:
        return text
    # Truncate at last full sentence within limit
    truncated = text[:max_chars]
    last_period = max(truncated.rfind("."), truncated.rfind("!"), truncated.rfind("?"))
    if last_period > max_chars * 0.6:
        return truncated[: last_period + 1]
    return truncated.rstrip() + "…"


def _parse_date(entry) -> str:
    try:
        published = entry.get("published") or entry.get("updated")
        if published:
            dt = date_parser.parse(published)
            return dt.strftime("%b %d, %Y %I:%M %p")
    except Exception:
        pass
    return ""


def _source_from_entry(entry) -> str:
    """Best-effort extraction of the publisher name."""
    # Google News wraps source in <source> tag accessible via entry.source
    src = entry.get("source", {})
    if isinstance(src, dict):
        return src.get("title", "")
    if hasattr(src, "title"):
        return src.title
    # Fall back to the domain from the link
    link = entry.get("link", "")
    m = re.search(r"https?://(?:www\.)?([^/]+)", link)
    return m.group(1) if m else ""


def get_top_news(count: int = 3) -> list[dict]:
    """
    Return the top `count` news stories from Google News RSS.
    Falls back to BBC/Sky if the primary feed fails.
    """
    feeds_to_try = [FEED_URL] + FALLBACK_FEEDS

    for url in feeds_to_try:
        try:
            feed = feedparser.parse(url)
            entries = feed.entries
            if not entries:
                continue

            stories = []
            for entry in entries[:count]:
                title = _clean_html(entry.get("title", "No Title"))
                summary = _clean_html(
                    entry.get("summary") or entry.get("description") or ""
                )
                # Google News summaries are often just the title repeated; skip if so
                if summary.lower().startswith(title.lower()[:40]):
                    summary = ""

                stories.append({
                    "title":   title,
                    "summary": _truncate(summary) if summary else "Click the link to read more.",
                    "link":    entry.get("link", "#"),
                    "source":  _source_from_entry(entry),
                    "date":    _parse_date(entry),
                })

            if stories:
                return stories

        except Exception:
            continue

    # Hard fallback — show a placeholder
    return [
        {
            "title":   "News feed unavailable",
            "summary": "Could not load news at this time. Check your internet connection.",
            "link":    "#",
            "source":  "",
            "date":    "",
        }
    ]
