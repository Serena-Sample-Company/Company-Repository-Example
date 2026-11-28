"""Granular role-based access control for enterprise workspaces (KAN-4)."""
from enum import Enum
from typing import Dict, Set


class Permission(str, Enum):
    READ = "read"
    WRITE = "write"
    MANAGE_MEMBERS = "manage_members"
    MANAGE_BILLING = "manage_billing"


ROLE_PERMISSIONS: Dict[str, Set[Permission]] = {
    "viewer": {Permission.READ},
    "editor": {Permission.READ, Permission.WRITE},
    "admin": {Permission.READ, Permission.WRITE, Permission.MANAGE_MEMBERS},
    "owner": set(Permission),
}


def has_permission(role: str, permission: Permission) -> bool:
    """Return True if `role` grants `permission`. Unknown roles grant nothing."""
    return permission in ROLE_PERMISSIONS.get(role, set())
