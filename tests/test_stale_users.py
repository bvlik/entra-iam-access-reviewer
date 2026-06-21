"""Tests for the pure staleness helper (no Graph needed)."""
from datetime import datetime, timezone

from entrareview.checks.stale_users import days_inactive

NOW = datetime(2026, 6, 21, tzinfo=timezone.utc)


def test_days_inactive_counts_correctly():
    assert days_inactive("2026-03-23T00:00:00Z", NOW) == 90


def test_none_when_no_signin():
    assert days_inactive(None, NOW) is None


def test_handles_offset_format():
    assert days_inactive("2026-06-11T00:00:00+00:00", NOW) == 10


def test_unparseable_returns_none():
    assert days_inactive("not-a-date", NOW) is None
