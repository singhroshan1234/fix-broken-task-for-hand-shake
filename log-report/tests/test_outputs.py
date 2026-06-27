import json
from pathlib import Path

REPORT_FILE = Path("/app/report.json")


def load_report():
    """Load the generated JSON report."""
    assert REPORT_FILE.exists(), "report.json was not created."

    with REPORT_FILE.open("r") as f:
        return json.load(f)


def test_report_exists():
    """Verify that the report file exists."""
    assert REPORT_FILE.exists()


def test_report_is_valid_json():
    """Verify that the report contains valid JSON."""
    load_report()


def test_required_fields_exist():
    """Verify that all required fields are present."""
    report = load_report()

    assert "total_requests" in report
    assert "unique_ips" in report
    assert "top_path" in report


def test_field_types():
    """Verify that each field has the correct data type."""
    report = load_report()

    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_ips"], int)
    assert isinstance(report["top_path"], str)


def test_expected_values():
    """
    Verify the expected values for the supplied access.log.
    """
    report = load_report()

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"