STOCKS = {
    "RKLB": "Rocket Lab USA",
    "CCL":  "Carnival Corp",
    "SI=F": "Silver",
    "LI":   "Li Auto",
    "LUNR": "Intuitive Machines",
}

NEWS_FEED = "https://news.google.com/rss?hl=en-US&gl=US&ceid=US:en"
NEWS_COUNT = 3

# Gmail OAuth scopes
GMAIL_SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
CREDENTIALS_FILE = "credentials.json"
TOKEN_FILE = "token.pickle"

# Keywords that flag an email as needing a reply
REPLY_KEYWORDS = [
    "?", "please reply", "reply", "respond", "let me know",
    "can you", "could you", "would you", "do you", "are you",
    "thoughts", "feedback", "review", "approve", "confirm",
]

HIGH_PRIORITY_KEYWORDS = [
    "urgent", "asap", "action required", "important", "deadline",
    "overdue", "critical", "immediately", "time sensitive", "follow up",
    "invoice", "payment", "decision needed",
]
