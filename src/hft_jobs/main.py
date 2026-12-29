"""Fetch one firm's board, filter to Data Engineer roles in NYC, print.

State/diff (only *new* roles), email alerts, and 5-minute scheduling
come in later PRs.
"""

from .filters import is_relevant
from .greenhouse import fetch_board

FIRM = "Jane Street"
BOARD_TOKEN = "janestreet"


def main() -> None:
    jobs = fetch_board(FIRM, BOARD_TOKEN)
    matches = [job for job in jobs if is_relevant(job)]
    print(f"{FIRM}: {len(jobs)} postings, {len(matches)} Data Engineer roles in NYC")
    for job in matches:
        print(f"- {job.title} | {job.location} | {job.url}")


if __name__ == "__main__":
    main()
