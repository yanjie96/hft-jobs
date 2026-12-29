"""The relevance rule: Data Engineer roles in NYC.

Deliberately simple and readable:
- title contains "data engineer" (case-insensitive), and
- location mentions New York.

Titles like "Senior Data Engineer" and "Data Engineer, Trading" match.
"Data Engineering Manager" does not ("data engineering" != "data engineer"
as a substring check on the full phrase... actually "data engineer" IS a
prefix of "data engineering", so we use a word-boundary regex to exclude it).
"""

import re

from .models import Job

_DATA_ENGINEER_RE = re.compile(r"\bdata engineer\b", re.IGNORECASE)


def is_data_engineer(job: Job) -> bool:
    return bool(_DATA_ENGINEER_RE.search(job.title))


def is_nyc(job: Job) -> bool:
    return "new york" in job.location.lower()


def is_relevant(job: Job) -> bool:
    return is_data_engineer(job) and is_nyc(job)
