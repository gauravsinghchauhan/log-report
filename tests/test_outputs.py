import json
from pathlib import Path


def test_report_exists():
    """Verifies success criterion 1: The report exists at /app/report.json."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_is_valid_json():
    """Verifies success criterion 2: The report is valid JSON."""
    report_path = Path("/app/report.json")
    with report_path.open() as handle:
        report = json.load(handle)

    assert isinstance(report, dict), "report.json should contain a JSON object"


def test_report_contains_expected_values():
    """Verifies success criterion 3: The report contains the correct values for the provided access log."""
    report_path = Path("/app/report.json")
    with report_path.open() as handle:
        report = json.load(handle)

    assert report["total_requests"] == 6, "total_requests should be 6"
    assert report["unique_ips"] == 3, "unique_ips should be 3"
    assert report["top_path"] == "/index.html", "top_path should be /index.html"


def test_alias_artifact_exists():
    """Verifies success criterion 4: The alias artifact exists at /app/out.json."""
    assert Path("/app/out.json").exists(), "no out.json artifact found"
