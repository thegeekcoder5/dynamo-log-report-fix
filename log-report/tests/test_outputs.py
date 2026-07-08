import json
from pathlib import Path


def test_report_exists():
    """Success criterion 1: /app/report.json exists."""
    assert Path("/app/report.json").exists(), "Missing /app/report.json"


def test_report_schema():
    """Success criterion 2: report contains the required JSON fields."""
    with open("/app/report.json") as f:
        report = json.load(f)

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_report_values():
    """Success criterion 3: report values match the supplied access log."""
    with open("/app/report.json") as f:
        report = json.load(f)

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"