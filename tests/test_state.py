from hft_jobs.models import Job
from hft_jobs.state import find_new, job_key, load_seen, save_seen


def make_job(id: str) -> Job:
    return Job(id=id, firm="Jane Street", title="Data Engineer",
               location="New York", url=f"https://example.com/{id}", description="")


def test_first_run_has_no_state(tmp_path):
    assert load_seen(tmp_path / "state.json") is None


def test_save_and_load_round_trip(tmp_path):
    path = tmp_path / "state.json"
    save_seen(path, {"Jane Street:1", "Jane Street:2"})
    assert load_seen(path) == {"Jane Street:1", "Jane Street:2"}


def test_find_new_returns_only_unseen():
    matches = [make_job("1"), make_job("2"), make_job("3")]
    seen = {job_key(matches[0]), job_key(matches[2])}
    assert [job.id for job in find_new(matches, seen)] == ["2"]
