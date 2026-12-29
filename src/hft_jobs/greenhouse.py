"""Fetch and normalize one firm's Greenhouse board.

Greenhouse exposes a public JSON API per board:
    GET https://boards-api.greenhouse.io/v1/boards/{board_token}/jobs?content=true
`content=true` matters: without it the response omits job descriptions,
which the filter needs.
"""

import html
import re

import requests

from .models import Job

API_URL = "https://boards-api.greenhouse.io/v1/boards/{token}/jobs"
_TAG_RE = re.compile(r"<[^>]+>")


def _strip_html(text: str) -> str:
    # Greenhouse escapes its HTML (&lt;p&gt;...), so unescape first, then strip tags.
    return _TAG_RE.sub(" ", html.unescape(text or ""))


def fetch_board(firm: str, board_token: str) -> list[Job]:
    resp = requests.get(
        API_URL.format(token=board_token),
        params={"content": "true"},
        timeout=30,
    )
    resp.raise_for_status()
    return [
        Job(
            id=str(raw["id"]),
            firm=firm,
            title=raw["title"],
            location=(raw.get("location") or {}).get("name", ""),
            url=raw["absolute_url"],
            description=_strip_html(raw.get("content", "")),
        )
        for raw in resp.json()["jobs"]
    ]
