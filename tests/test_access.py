"""Account, session and private-record checks for the local midpoint demo."""

import json
import sqlite3

import pytest

from lwd.data import access


PASSWORD = "fictional-test-password"


@pytest.fixture
def store(tmp_path):
    path = tmp_path / "app.sqlite"
    access.init_store(path)
    return path


def test_password_is_salted_and_not_stored_in_plaintext(store):
    access.create_user(store, "resident-a", PASSWORD, "resident")
    access.create_user(store, "resident-b", PASSWORD, "resident")
    with sqlite3.connect(store) as conn:
        rows = conn.execute("SELECT password_hash, salt FROM users ORDER BY username").fetchall()
    assert rows[0][0] != rows[1][0]
    assert rows[0][1] != rows[1][1]
    assert PASSWORD.encode() not in store.read_bytes()
    assert access.authenticate(store, "resident-a", PASSWORD)["role"] == "resident"


def test_invalid_password_and_unknown_account_do_not_authenticate(store):
    access.create_user(store, "resident-a", PASSWORD, "resident")
    assert access.authenticate(store, "resident-a", "wrong password") is None
    assert access.authenticate(store, "nobody", PASSWORD) is None
    assert access.authenticate(store, "resident-a", "") is None


@pytest.mark.parametrize("username,password,role", [
    ("resident", PASSWORD, "administrator"),
    ("resident", "short", "resident"),
    ("not an account", PASSWORD, "resident"),
    ("resident", PASSWORD, "Resident"),
])
def test_invalid_accounts_are_refused(store, username, password, role):
    with pytest.raises(ValueError):
        access.create_user(store, username, password, role)


def test_duplicate_account_is_not_overwritten(store):
    access.create_user(store, "resident-a", PASSWORD, "resident")
    with pytest.raises(ValueError):
        access.create_user(store, "resident-a", "replacement-password", "planner")
    assert access.authenticate(store, "resident-a", PASSWORD)["role"] == "resident"


def test_sessions_are_opaque_expire_and_logout_revokes_them(store, monkeypatch):
    now = [1_800_000_000.0]
    monkeypatch.setattr(access.time, "time", lambda: now[0])
    user_id = access.create_user(store, "resident-a", PASSWORD, "resident")
    first = access.authenticate(store, "resident-a", PASSWORD)
    second = access.authenticate(store, "resident-a", PASSWORD)
    assert first["token"] != second["token"]
    assert first["csrf"] != second["csrf"]
    assert first["token"].encode() not in store.read_bytes()
    identity = access.get_session(store, first["token"])
    assert identity["user_id"] == user_id
    assert identity["role"] == "resident"
    assert "token" not in identity
    assert access.get_session(store, "forged-token-that-is-not-real-1234567890") is None
    access.logout(store, first["token"])
    assert access.get_session(store, first["token"]) is None
    assert access.get_session(store, second["token"]) is not None
    now[0] += access.SESSION_TTL_SECONDS + 1
    assert access.get_session(store, second["token"]) is None


def test_login_throttling_expires_and_does_not_block_other_users(store, monkeypatch):
    now = [1_800_000_000.0]
    monkeypatch.setattr(access.time, "time", lambda: now[0])
    access.create_user(store, "resident-a", PASSWORD, "resident")
    access.create_user(store, "resident-b", PASSWORD, "resident")
    for _ in range(access.MAX_FAILED_ATTEMPTS):
        assert access.authenticate(store, "resident-a", "wrong password") is None
    assert access.authenticate(store, "resident-a", PASSWORD) is None
    assert access.authenticate(store, "resident-b", PASSWORD) is not None
    now[0] += access.LOGIN_WINDOW_SECONDS + 1
    assert access.authenticate(store, "resident-a", PASSWORD) is not None


def test_saved_outings_are_owned_and_planner_cannot_save_private_outings(store):
    owner = access.create_user(store, "resident-a", PASSWORD, "resident")
    other = access.create_user(store, "resident-b", PASSWORD, "resident")
    planner = access.create_user(store, "planner", PASSWORD, "planner")
    outing = {"outing_id": "fictional", "origin": "Station"}
    result = {"outing_id": "fictional", "status": "works_by_timetable"}
    saved_id = access.save_outing(store, owner, outing, result)
    saved = access.get_saved_outing(store, owner, saved_id)
    assert saved["outing"] == outing
    assert saved["result"] == result
    assert saved["user_id"] == owner
    assert access.get_saved_outing(store, other, saved_id) is None
    assert access.get_saved_outing(store, planner, saved_id) is None
    assert access.get_saved_outing(store, owner, "1 OR 1=1") is None
    assert [x["id"] for x in access.list_saved_outings(store, owner)] == [saved_id]
    assert access.list_saved_outings(store, other) == []
    assert access.list_saved_outings(store, planner) == []
    with pytest.raises(PermissionError):
        access.save_outing(store, planner, outing, result)
    with pytest.raises(PermissionError):
        access.save_outing(store, 99999, outing, result)


def test_setup_creates_fictional_accounts_without_overwriting(tmp_path):
    store = tmp_path / "app.sqlite"
    secrets = tmp_path / "secrets" / "demo-accounts.txt"
    names = access.setup_demo_accounts(store, secrets)
    assert names == ["resident-a", "resident-b", "planner"]
    credentials = secrets.read_text(encoding="utf-8")
    assert all(name in credentials for name in names)
    original_db = store.read_bytes()
    with pytest.raises((FileExistsError, ValueError)):
        access.setup_demo_accounts(store, secrets)
    assert secrets.read_text(encoding="utf-8") == credentials
    assert store.read_bytes() == original_db
    with sqlite3.connect(store) as conn:
        assert conn.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 3


def test_setup_does_not_replace_an_existing_account(tmp_path):
    store = tmp_path / "app.sqlite"
    access.init_store(store)
    access.create_user(store, "resident-a", PASSWORD, "resident")
    secrets = tmp_path / "secrets" / "demo-accounts.txt"
    with pytest.raises(ValueError):
        access.setup_demo_accounts(store, secrets)
    assert not secrets.exists()
    assert access.authenticate(store, "resident-a", PASSWORD) is not None


def test_unknown_store_is_not_silently_created(tmp_path):
    path = tmp_path / "missing.sqlite"
    with pytest.raises(FileNotFoundError):
        access.authenticate(path, "resident-a", PASSWORD)
    assert not path.exists()
