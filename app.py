from flask import Flask, render_template, jsonify
from datetime import datetime

import config
from modules.stocks import get_stock_data
from modules.news import get_top_news
from modules.email_fetcher import get_emails

app = Flask(__name__)


def _fetch_all():
    stocks    = get_stock_data(config.STOCKS)
    news      = get_top_news(config.NEWS_COUNT)
    email_data = get_emails()
    return stocks, news, email_data


@app.route("/")
def index():
    stocks, news, email_data = _fetch_all()
    return render_template(
        "index.html",
        stocks=stocks,
        news=news,
        email_data=email_data,
        now=datetime.now(),
    )


@app.route("/api/refresh")
def api_refresh():
    stocks, news, email_data = _fetch_all()
    return jsonify({
        "stocks":     stocks,
        "news":       news,
        "emails":     email_data["emails"],
        "email_error": email_data["error"],
        "refreshed_at": datetime.now().strftime("%I:%M:%S %p"),
    })


if __name__ == "__main__":
    print("\n  Daily Briefing running at  http://127.0.0.1:5000\n")
    app.run(debug=True, port=5000)
