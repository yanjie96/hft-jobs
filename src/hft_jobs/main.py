"""Poll -> filter -> diff against state -> report new Data Engineer NYC roles.

First run seeds state.json silently (no alerts for roles that already
exist). Email + 5-minute scheduling come in later PRs.
"""

from pathlib import Path

from .filters import is_relevant
from .greenhouse import fetch_board
from .state import find_new, job_key, load_seen, save_seen

FIRM = "Jane Street"
BOARD_TOKEN = "janestreet"
STATE_PATH = Path("state.json")


def main() -> None:
    jobs = fetch_board(FIRM, BOARD_TOKEN)
    matches = [job for job in jobs if is_relevant(job)]

    seen = load_seen(STATE_PATH)
    if seen is None:
        save_seen(STATE_PATH, {job_key(job) for job in matches})
        print(f"First run: seeded {len(matches)} existing matches, no alerts.")
        return

    new = find_new(matches, seen)
    save_seen(STATE_PATH, seen | {job_key(job) for job in matches})
    print(f"{FIRM}: {len(matches)} matches, {len(new)} new")
    for job in new:
        print(f"NEW: {job.title} | {job.location} | {job.url}")


if __name__ == "__main__":
    main()
