"""PR 1: fetch one firm's Greenhouse board and print a summary.

No filtering, state, or alerts yet — those come in later, separate PRs.
Polling cadence decision: every 5 minutes (scheduling is a later PR;
for now you run this by hand).
"""

from .greenhouse import fetch_board

FIRM = "Jane Street"
BOARD_TOKEN = "janestreet"


def main() -> None:
    jobs = fetch_board(FIRM, BOARD_TOKEN)
    print(f"{FIRM}: {len(jobs)} postings")
    for job in jobs[:5]:
        print(f"- {job.title} | {job.location}")
    print("...")


if __name__ == "__main__":
    main()
