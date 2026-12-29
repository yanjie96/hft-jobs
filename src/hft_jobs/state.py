"""Remember which matching jobs we've already seen, so we only alert on new ones.

State is a JSON file: {"seen": ["Jane Street:123", ...]}.
A job's key is "firm:id" because ids are only unique within a firm.
"""

import json
from pathlib import Path

from .models import Job


def job_key(job: Job) -> str:
    return f"{job.firm}:{job.id}"


def load_seen(path: Path) -> set[str] | None:
    """Return the seen keys, or None if there's no state file yet.

    None (first run) is different from an empty set: on the first run we
    seed the state silently instead of alerting on every existing role.
    """
    if not path.exists():
        return None
    return set(json.loads(path.read_text())["seen"])


def save_seen(path: Path, seen: set[str]) -> None:
    path.write_text(json.dumps({"seen": sorted(seen)}, indent=2) + "\n")


def find_new(matches: list[Job], seen: set[str]) -> list[Job]:
    return [job for job in matches if job_key(job) not in seen]
