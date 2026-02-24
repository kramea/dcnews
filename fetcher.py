import html
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

import feedparser
import requests
from dateutil import parser as dateparser

from feeds import BOOST_KEYWORDS, RELEVANCE_KEYWORDS, RSS_FEEDS

FETCH_TIMEOUT = 8
MAX_ARTICLES_PER_FEED = 25
HEADERS = {"User-Agent": "DCNewsBot/1.0 (data center and AI infrastructure news aggregator)"}


def _strip_html(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text or "")
    text = re.sub(r"\s+", " ", text)
    return html.unescape(text).strip()


def _parse_date(entry) -> datetime:
    for attr in ("published_parsed", "updated_parsed"):
        val = getattr(entry, attr, None)
        if val:
            try:
                return datetime(*val[:6])
            except Exception:
                pass
    for attr in ("published", "updated"):
        val = getattr(entry, attr, None)
        if val:
            try:
                return dateparser.parse(val, ignoretz=True)
            except Exception:
                pass
    return datetime(2000, 1, 1)


def _human_age(dt: datetime) -> str:
    delta = datetime.utcnow() - dt
    if delta.days >= 30:
        return dt.strftime("%b %d, %Y")
    if delta.days >= 7:
        return dt.strftime("%b %d")
    if delta.days >= 1:
        return f"{delta.days}d ago"
    hours = delta.seconds // 3600
    if hours >= 1:
        return f"{hours}h ago"
    mins = delta.seconds // 60
    return f"{mins}m ago" if mins > 0 else "just now"


def _score_article(title: str, summary: str):
    haystack = (title + " " + summary).lower()

    matched = [kw for kw in RELEVANCE_KEYWORDS if kw.lower() in haystack]
    is_relevant = len(matched) > 0

    boost_matched = [kw for kw in BOOST_KEYWORDS if kw.lower() in haystack]
    score = len(boost_matched)

    # Return unique display keywords, capped at 5
    display_kws = list(dict.fromkeys(matched))[:5]
    return is_relevant, score, display_kws


def fetch_feed(feed_meta: dict) -> list[dict]:
    try:
        resp = requests.get(feed_meta["url"], timeout=FETCH_TIMEOUT, headers=HEADERS)
        resp.raise_for_status()
        parsed = feedparser.parse(resp.content)
    except Exception:
        return []

    articles = []
    for entry in parsed.entries[:MAX_ARTICLES_PER_FEED]:
        title = _strip_html(getattr(entry, "title", ""))
        summary_raw = getattr(entry, "summary", "") or getattr(entry, "description", "") or ""
        summary = _strip_html(summary_raw)[:500]
        link = getattr(entry, "link", "#")

        if not title or not link or link == "#":
            continue

        pub_dt = _parse_date(entry)
        is_relevant, score, matched_kws = _score_article(title, summary)

        if not is_relevant:
            continue

        articles.append(
            {
                "title": title,
                "summary": summary,
                "link": link,
                "source": feed_meta["name"],
                "published_dt": pub_dt,
                "age": _human_age(pub_dt),
                "relevance_score": score,
                "matched_keywords": matched_kws,
            }
        )

    return articles


def fetch_all_articles() -> list[dict]:
    all_articles = []

    with ThreadPoolExecutor(max_workers=8) as executor:
        futures = {executor.submit(fetch_feed, feed): feed for feed in RSS_FEEDS}
        for future in as_completed(futures):
            try:
                all_articles.extend(future.result())
            except Exception:
                pass

    # Deduplicate by URL
    seen_links: set[str] = set()
    deduped = []
    for article in all_articles:
        if article["link"] not in seen_links:
            seen_links.add(article["link"])
            deduped.append(article)

    deduped.sort(key=lambda a: a["published_dt"], reverse=True)
    return deduped
