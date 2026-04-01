"""
Gmail integration using OAuth 2.0.

Setup (one-time):
  1. Go to https://console.cloud.google.com/
  2. Create a project → Enable the Gmail API
  3. Create OAuth 2.0 credentials (Desktop app) → Download as credentials.json
  4. Place credentials.json in the project root
  5. Run the app; a browser window will open to authorise access
  6. token.pickle is saved automatically for future runs
"""

import os
import base64
import pickle
import re
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone

from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

import config


# ---------------------------------------------------------------------------
# Auth helpers
# ---------------------------------------------------------------------------

def _get_service():
    creds = None
    if os.path.exists(config.TOKEN_FILE):
        with open(config.TOKEN_FILE, "rb") as fh:
            creds = pickle.load(fh)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                config.CREDENTIALS_FILE, config.GMAIL_SCOPES
            )
            creds = flow.run_local_server(port=0)
        with open(config.TOKEN_FILE, "wb") as fh:
            pickle.dump(creds, fh)

    return build("gmail", "v1", credentials=creds)


# ---------------------------------------------------------------------------
# Priority logic
# ---------------------------------------------------------------------------

def _score_email(subject: str, snippet: str) -> tuple[str, list[str]]:
    """
    Return (priority_label, reasons) where priority_label is
    'HIGH', 'MEDIUM', or 'LOW'.
    """
    text = (subject + " " + snippet).lower()
    reasons = []

    for kw in config.HIGH_PRIORITY_KEYWORDS:
        if kw in text:
            reasons.append(f'"{kw}"')

    if reasons:
        return "HIGH", reasons

    needs_reply = any(kw in text for kw in config.REPLY_KEYWORDS)
    if needs_reply:
        return "MEDIUM", ["may require a reply"]

    return "LOW", ["informational"]


def _decode_body(payload: dict) -> str:
    """Extract plain-text body from a Gmail message payload."""
    body = ""
    if payload.get("body", {}).get("data"):
        body = base64.urlsafe_b64decode(payload["body"]["data"]).decode("utf-8", errors="replace")
    elif payload.get("parts"):
        for part in payload["parts"]:
            if part.get("mimeType") == "text/plain" and part.get("body", {}).get("data"):
                body = base64.urlsafe_b64decode(part["body"]["data"]).decode("utf-8", errors="replace")
                break
    return body[:600]


def _header(headers: list[dict], name: str) -> str:
    for h in headers:
        if h["name"].lower() == name.lower():
            return h["value"]
    return ""


def _format_date(raw: str) -> str:
    try:
        dt = parsedate_to_datetime(raw)
        now = datetime.now(timezone.utc)
        diff = now - dt
        if diff.total_seconds() < 3600:
            mins = int(diff.total_seconds() / 60)
            return f"{mins}m ago"
        if diff.days == 0:
            hrs = int(diff.total_seconds() / 3600)
            return f"{hrs}h ago"
        if diff.days == 1:
            return "Yesterday"
        return dt.strftime("%b %d")
    except Exception:
        return raw


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def get_emails(max_results: int = 20) -> dict:
    """
    Returns {'emails': [...], 'error': None} on success
    or      {'emails': [], 'error': '<message>'} when Gmail is not configured.

    Each email dict has:
      sender, sender_short, subject, snippet, priority, reasons, date_str, message_id
    """
    if not os.path.exists(config.CREDENTIALS_FILE) and not os.path.exists(config.TOKEN_FILE):
        return {
            "emails": [],
            "error": "not_configured",
        }

    try:
        service = _get_service()
        result = service.users().messages().list(
            userId="me",
            labelIds=["INBOX", "UNREAD"],
            maxResults=max_results,
        ).execute()

        messages = result.get("messages", [])
        emails = []

        for msg_stub in messages:
            msg = service.users().messages().get(
                userId="me", id=msg_stub["id"], format="full"
            ).execute()

            headers = msg.get("payload", {}).get("headers", [])
            subject = _header(headers, "Subject") or "(No Subject)"
            sender  = _header(headers, "From") or "Unknown"
            date_raw = _header(headers, "Date") or ""
            snippet = msg.get("snippet", "")

            # Shorten sender to display name only
            m = re.match(r'"?([^"<]+)"?\s*<?[^>]*>?', sender)
            sender_short = m.group(1).strip() if m else sender.split("@")[0]

            priority, reasons = _score_email(subject, snippet)

            emails.append({
                "message_id":   msg_stub["id"],
                "sender":       sender,
                "sender_short": sender_short,
                "subject":      subject,
                "snippet":      snippet,
                "priority":     priority,
                "reasons":      reasons,
                "date_str":     _format_date(date_raw),
            })

        # Sort: HIGH → MEDIUM → LOW
        order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
        emails.sort(key=lambda e: order[e["priority"]])

        return {"emails": emails, "error": None}

    except Exception as exc:
        return {"emails": [], "error": str(exc)}
