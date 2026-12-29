from hft_jobs.filters import is_relevant
from hft_jobs.models import Job


def make_job(**overrides) -> Job:
    fields = dict(
        id="1",
        firm="Jane Street",
        title="Data Engineer",
        location="New York, New York, United States",
        url="https://example.com/job/1",
        description="",
    )
    fields.update(overrides)
    return Job(**fields)


def test_data_engineer_nyc_is_relevant():
    assert is_relevant(make_job())


def test_senior_data_engineer_matches():
    assert is_relevant(make_job(title="Senior Data Engineer, Trading"))


def test_data_engineering_manager_does_not_match():
    assert not is_relevant(make_job(title="Data Engineering Manager"))


def test_non_nyc_does_not_match():
    assert not is_relevant(make_job(location="London, England, United Kingdom"))


def test_other_title_does_not_match():
    assert not is_relevant(make_job(title="Data Scientist"))
