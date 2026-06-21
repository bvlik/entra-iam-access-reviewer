"""STALE-USERS: enabled accounts inactive beyond a threshold."""
from __future__ import annotations

from datetime import datetime, timezone
from typing import TYPE_CHECKING

from ..models import Finding, Severity
from .base import Check

if TYPE_CHECKING:
    from ..config import Settings
    from ..graph import GraphClient


def days_inactive(last_sign_in_iso: str | None, now: datetime) -> int | None:
    """Pure helper: days since last sign-in, or None if unknown/unparseable."""
    if not last_sign_in_iso:
        return None
    iso = last_sign_in_iso.replace("Z", "+00:00")
    try:
        last = datetime.fromisoformat(iso)
    except ValueError:
        return None
    return (now - last).days


class StaleUsersCheck(Check):
    id = "STALE-USERS"
    title = "Stale (inactive) accounts"

    def run(self, client: GraphClient, settings: Settings) -> list[Finding]:
        now = datetime.now(timezone.utc)
        stale: list[str] = []
        for u in client.get_all(
            "/users", {"$select": "userPrincipalName,accountEnabled,signInActivity"}
        ):
            if not u.get("accountEnabled"):
                continue
            activity = u.get("signInActivity") or {}
            days = days_inactive(activity.get("lastSignInDateTime"), now)
            if days is not None and days > settings.stale_days:
                stale.append(f"{u.get('userPrincipalName')} ({days}d)")

        if not stale:
            return []
        return [
            Finding(
                check_id=self.id,
                title=f"{len(stale)} enabled account(s) inactive > {settings.stale_days} days",
                severity=Severity.MEDIUM,
                detail="Dormant enabled accounts widen the attack surface; review and disable/remove them.",
                evidence={"sample": stale[:25], "total": len(stale)},
            )
        ]
