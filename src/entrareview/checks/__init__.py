"""Check registry."""
from .guest_users import GuestUsersCheck
from .privileged_roles import PrivilegedRolesCheck
from .stale_users import StaleUsersCheck

ALL_CHECKS = [
    StaleUsersCheck(),
    GuestUsersCheck(),
    PrivilegedRolesCheck(),
]
