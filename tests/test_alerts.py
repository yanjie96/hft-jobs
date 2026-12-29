from hft_jobs.alerts import format_email
from hft_jobs.models import Job


def make_job(id: str, firm: str = "Jane Street") -> Job:
    return Job(id=id, firm=firm, title="Data Engineer", location="New York",
               url=f"https://example.com/{id}", description="")


def test_single_job_subject_names_firm_and_title():
    subject, body = format_email([make_job("1")])
    assert subject == "New Data Engineer role in NYC: Jane Street — Data Engineer"
    assert "https://example.com/1" in body


def test_multiple_jobs_subject_counts_them():
    subject, body = format_email([make_job("1"), make_job("2", firm="HRT")])
    assert subject == "2 new Data Engineer roles in NYC"
    assert "Jane Street" in body and "HRT" in body
