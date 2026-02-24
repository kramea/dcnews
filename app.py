import threading
from datetime import datetime, timedelta

from flask import Flask, jsonify, redirect, render_template, url_for

from fetcher import fetch_all_articles

app = Flask(__name__)

CACHE_TTL_MINUTES = 15
CACHE: dict = {
    "articles": [],
    "timestamp": None,
    "lock": threading.Lock(),
}


def get_articles():
    with CACHE["lock"]:
        now = datetime.utcnow()
        if CACHE["timestamp"] is None or (now - CACHE["timestamp"]) > timedelta(minutes=CACHE_TTL_MINUTES):
            articles = fetch_all_articles()
            CACHE["articles"] = articles
            CACHE["timestamp"] = now
        return CACHE["articles"], CACHE["timestamp"]


@app.route("/")
def index():
    articles, last_updated = get_articles()
    sources = sorted({a["source"] for a in articles})
    age_delta = datetime.utcnow() - last_updated if last_updated else None
    if age_delta:
        mins = int(age_delta.total_seconds() // 60)
        last_updated_str = f"{mins}m ago" if mins > 0 else "just now"
    else:
        last_updated_str = "never"
    return render_template(
        "index.html",
        articles=articles,
        sources=sources,
        total_count=len(articles),
        last_updated=last_updated_str,
    )


@app.route("/refresh")
def refresh():
    with CACHE["lock"]:
        CACHE["timestamp"] = None
    get_articles()
    return redirect(url_for("index"))


@app.route("/api/articles")
def api_articles():
    articles, _ = get_articles()
    # Convert datetime to ISO string for JSON serialization
    serializable = []
    for a in articles:
        entry = dict(a)
        entry["published_dt"] = a["published_dt"].isoformat()
        serializable.append(entry)
    return jsonify(serializable)


if __name__ == "__main__":
    app.run(debug=True)
