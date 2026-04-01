# Claudebriefing

A personal daily briefing dashboard showing priority emails, top news stories, and live market data.

## Features

- **Priority Inbox** — unread Gmail messages ranked HIGH / MEDIUM / LOW based on subject and content
- **Top Stories** — 1–3 headlines with summaries from Google News RSS
- **Markets** — live price, change, and direction for RKLB, CCL, Silver, LI, LUNR
- **One-click refresh** — updates all sections without a page reload

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. (Optional) Connect Gmail — see below
# 3. Start the app
python app.py

# 4. Open http://127.0.0.1:5000
```

## Gmail Setup (one-time)

Without Gmail connected the dashboard still shows news and markets; the email panel shows setup instructions.

1. Go to [Google Cloud Console](https://console.cloud.google.com/) and create a project
2. Enable the **Gmail API** for that project
3. Create **OAuth 2.0 credentials** (Desktop App type) and download the file
4. Save it as `credentials.json` in this project folder
5. Start the app — a browser tab opens once for authorisation; `token.pickle` is saved for future runs

## Stocks Tracked

| Ticker | Name |
|--------|------|
| RKLB   | Rocket Lab USA |
| CCL    | Carnival Corp  |
| SILVER (SI=F) | Silver Futures |
| LI     | Li Auto        |
| LUNR   | Intuitive Machines |
