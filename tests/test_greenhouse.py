"""Normalization test with a fake Greenhouse response (no network)."""

from unittest.mock import Mock, patch

from hft_jobs.greenhouse import fetch_board

FAKE_RESPONSE = {
    "jobs": [
        {
            "id": 123,
            "title": "Data Engineer",
            "location": {"name": "New York, New York, United States"},
            "absolute_url": "https://example.com/job/123",
            "content": "&lt;p&gt;Write &lt;b&gt;Python&lt;/b&gt; and SQL.&lt;/p&gt;",
        }
    ]
}


def test_fetch_board_normalizes_jobs():
    mock_response = Mock()
    mock_response.json.return_value = FAKE_RESPONSE
    mock_response.raise_for_status.return_value = None

    with patch("hft_jobs.greenhouse.requests.get", return_value=mock_response) as mock_get:
        jobs = fetch_board("Jane Street", "janestreet")

    # content=true is required, or Greenhouse omits descriptions
    assert mock_get.call_args.kwargs["params"] == {"content": "true"}

    assert len(jobs) == 1
    job = jobs[0]
    assert job.id == "123"
    assert job.firm == "Jane Street"
    assert job.title == "Data Engineer"
    assert job.location == "New York, New York, United States"
    assert "Python" in job.description and "<" not in job.description
