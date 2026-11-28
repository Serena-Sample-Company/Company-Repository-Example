from src.rbac import Permission, has_permission


def test_viewer_can_only_read():
    assert has_permission("viewer", Permission.READ)
    assert not has_permission("viewer", Permission.WRITE)


def test_admin_cannot_manage_billing():
    assert has_permission("admin", Permission.MANAGE_MEMBERS)
    assert not has_permission("admin", Permission.MANAGE_BILLING)


def test_owner_has_everything():
    assert all(has_permission("owner", p) for p in Permission)


def test_unknown_role_denied():
    assert not has_permission("intern", Permission.READ)
