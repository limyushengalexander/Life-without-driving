"""Local fictional accounts, sessions and private outing records.

All account and saved-record storage stays in this data layer. Callers must obtain
the user ID and role from get_session, never from a form's claimed identity.
The web layer enforces allowed routes and CSRF; this layer additionally enforces
ownership when reading saved outings and permits only residents to save them.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
import secrets
import sqlite3
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path


PASSWORD_ITERATIONS = 600_000
SESSION_TTL_SECONDS = 8 * 60 * 60
LOGIN_WINDOW_SECONDS = 5 * 60
MAX_FAILED_ATTEMPTS = 5
ROLES = frozenset(("resident", "planner"))
USERNAME = re.compile(r"[a-z0-9][a-z0-9_-]{2,39}\Z")
TOKEN = re.compile(r"[A-Za-z0-9_-]{32,256}\Z")
DEMO_ACCOUNTS = (("resident-a", "resident"), ("resident-b", "resident"), ("planner", "planner"))

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    role TEXT NOT NULL CHECK (role IN ('resident', 'planner')),
    password_hash TEXT NOT NULL,
    salt TEXT NOT NULL,
    iterations INTEGER NOT NULL,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS sessions (
    token_hash TEXT PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    csrf TEXT NOT NULL,
    expires_at REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS login_attempts (
    username TEXT PRIMARY KEY,
    failed_count INTEGER NOT NULL,
    started_at REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS saved_outings (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    outing_json TEXT NOT NULL,
    result_json TEXT NOT NULL,
    created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS saved_outings_owner ON saved_outings(user_id, id);
"""


def _utc_now() -> str:
    return datetime.fromtimestamp(time.time(), timezone.utc).isoformat(timespec="seconds")


@contextmanager
def _connection(path):
    p = Path(path)
    if not p.is_file():
        raise FileNotFoundError(f"Account database not found: {p}. Run scripts/setup_demo.py first.")
    conn = sqlite3.connect(str(p), timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
    finally:
        conn.close()


def init_store(path) -> None:
    """Create tables without replacing any existing accounts or records."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(p))
    try:
        with conn:
            conn.executescript(SCHEMA)
    finally:
        conn.close()


def _username(value) -> str:
    return value.strip().lower() if isinstance(value, str) else ""


def _password_hash(password: str, salt: bytes, iterations: int = PASSWORD_ITERATIONS) -> str:
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations).hex()


def _insert_user(conn, username: str, password: str, role: str) -> int:
    username = _username(username)
    if not USERNAME.fullmatch(username):
        raise ValueError("Usernames must be 3–40 letters, numbers, underscores or hyphens.")
    if role not in ROLES:
        raise ValueError("Role must be resident or planner.")
    if not isinstance(password, str) or not 12 <= len(password) <= 128:
        raise ValueError("Passwords must contain 12–128 characters.")
    if conn.execute("SELECT 1 FROM users WHERE username = ?", (username,)).fetchone():
        raise ValueError(f"Account {username} already exists; it was not changed.")
    salt = secrets.token_bytes(16)
    cursor = conn.execute(
        "INSERT INTO users (username, role, password_hash, salt, iterations, created_at) VALUES (?, ?, ?, ?, ?, ?)",
        (username, role, _password_hash(password, salt), salt.hex(), PASSWORD_ITERATIONS, _utc_now()),
    )
    return cursor.lastrowid


def create_user(path, username: str, password: str, role: str) -> int:
    """Create one fictional account; duplicates are refused, not updated."""
    with _connection(path) as conn, conn:
        conn.execute("BEGIN IMMEDIATE")
        return _insert_user(conn, username, password, role)


def _token_hash(token) -> str | None:
    if not isinstance(token, str) or not TOKEN.fullmatch(token):
        return None
    return hashlib.sha256(token.encode("ascii")).hexdigest()


def authenticate(path, username: str, password: str) -> dict | None:
    """Return a fresh session, or None for bad credentials/throttled attempts.

    Five failures within five minutes temporarily stop login for that username.
    An unknown account performs the same slow password derivation. This is a
    local-demo protection, not a replacement for deployment-level rate limits.
    """
    username = _username(username)
    if not USERNAME.fullmatch(username) or not isinstance(password, str) or len(password) > 128:
        return None
    now = time.time()
    with _connection(path) as conn, conn:
        conn.execute("BEGIN IMMEDIATE")
        conn.execute("DELETE FROM login_attempts WHERE started_at <= ?", (now - LOGIN_WINDOW_SECONDS,))
        attempt = conn.execute("SELECT * FROM login_attempts WHERE username = ?", (username,)).fetchone()
        if attempt and attempt["failed_count"] >= MAX_FAILED_ATTEMPTS:
            return None
        user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        salt = bytes.fromhex(user["salt"]) if user else b"local-demo-dummy!"
        iterations = user["iterations"] if user else PASSWORD_ITERATIONS
        candidate = _password_hash(password, salt, iterations)
        valid = hmac.compare_digest(candidate, user["password_hash"] if user else "0" * 64)
        if not user or not valid:
            conn.execute(
                "INSERT INTO login_attempts (username, failed_count, started_at) VALUES (?, 1, ?) "
                "ON CONFLICT(username) DO UPDATE SET failed_count = failed_count + 1",
                (username, now),
            )
            return None
        conn.execute("DELETE FROM login_attempts WHERE username = ?", (username,))
        conn.execute("DELETE FROM sessions WHERE expires_at <= ?", (now,))
        token, csrf = secrets.token_urlsafe(32), secrets.token_urlsafe(32)
        expires = now + SESSION_TTL_SECONDS
        conn.execute(
            "INSERT INTO sessions (token_hash, user_id, csrf, expires_at) VALUES (?, ?, ?, ?)",
            (_token_hash(token), user["id"], csrf, expires),
        )
        return {"token": token, "csrf": csrf, "user_id": user["id"], "username": user["username"],
                "role": user["role"], "expires_at": expires}


def get_session(path, token: str) -> dict | None:
    """Resolve a valid, unexpired opaque token to the server's account identity."""
    digest = _token_hash(token)
    if digest is None:
        return None
    with _connection(path) as conn, conn:
        row = conn.execute(
            "SELECT u.id AS user_id, u.username, u.role, s.csrf, s.expires_at "
            "FROM sessions s JOIN users u ON u.id = s.user_id WHERE s.token_hash = ?",
            (digest,),
        ).fetchone()
        if row is None:
            return None
        if row["expires_at"] <= time.time():
            conn.execute("DELETE FROM sessions WHERE token_hash = ?", (digest,))
            return None
        return dict(row)


def logout(path, token: str) -> None:
    digest = _token_hash(token)
    if digest is not None:
        with _connection(path) as conn, conn:
            conn.execute("DELETE FROM sessions WHERE token_hash = ?", (digest,))


def _saved(row) -> dict:
    return {"id": row["id"], "user_id": row["user_id"], "outing": json.loads(row["outing_json"]),
            "result": json.loads(row["result_json"]), "created_at": row["created_at"]}


def save_outing(path, user_id: int, outing: dict, result: dict) -> int:
    """Save a fictional outing for an existing resident, never for a planner."""
    if not isinstance(outing, dict) or not isinstance(result, dict):
        raise ValueError("Outing and result must be objects.")
    outing_json, result_json = (json.dumps(value, ensure_ascii=False, allow_nan=False) for value in (outing, result))
    if len(outing_json) + len(result_json) > 128_000:
        raise ValueError("Outing record is too large.")
    with _connection(path) as conn, conn:
        conn.execute("BEGIN IMMEDIATE")
        user = conn.execute("SELECT role FROM users WHERE id = ?", (user_id,)).fetchone()
        if user is None or user["role"] != "resident":
            raise PermissionError("Only a resident can save a private outing.")
        cursor = conn.execute(
            "INSERT INTO saved_outings (user_id, outing_json, result_json, created_at) VALUES (?, ?, ?, ?)",
            (user_id, outing_json, result_json, _utc_now()),
        )
        return cursor.lastrowid


def list_saved_outings(path, user_id: int) -> list[dict]:
    with _connection(path) as conn:
        return [_saved(row) for row in conn.execute(
            "SELECT * FROM saved_outings WHERE user_id = ? ORDER BY id DESC", (user_id,)
        )]


def get_saved_outing(path, user_id: int, saved_id: int) -> dict | None:
    with _connection(path) as conn:
        row = conn.execute(
            "SELECT * FROM saved_outings WHERE id = ? AND user_id = ?", (saved_id, user_id)
        ).fetchone()
        return _saved(row) if row else None


def setup_demo_accounts(path, credentials_path) -> list[str]:
    """Create three fictional accounts and an exclusive local credentials file.

    Existing files/accounts are never replaced. The caller should keep the file
    under the git-ignored secrets/ directory and never show it in a recording.
    """
    credentials = Path(credentials_path)
    if credentials.exists():
        raise FileExistsError(f"Credentials already exist at {credentials}; nothing was changed.")
    init_store(path)
    created_file = False
    try:
        with _connection(path) as conn, conn:
            conn.execute("BEGIN IMMEDIATE")
            for username, _ in DEMO_ACCOUNTS:
                if conn.execute("SELECT 1 FROM users WHERE username = ?", (username,)).fetchone():
                    raise ValueError(f"Account {username} already exists; no demo accounts were changed.")
            credentials.parent.mkdir(parents=True, exist_ok=True)
            descriptor = os.open(str(credentials), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            created_file = True
            with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as file:
                file.write("Life Without Driving — fictional local demo accounts\n")
                file.write("Keep this file local. Do not commit it or include it in a video.\n\n")
                for username, role in DEMO_ACCOUNTS:
                    password = secrets.token_urlsafe(18)
                    _insert_user(conn, username, password, role)
                    file.write(f"Username: {username}\nRole: {role}\nPassword: {password}\n\n")
                file.flush()
                os.fsync(file.fileno())
    except BaseException:
        if created_file:
            credentials.unlink(missing_ok=True)
        raise
    return [username for username, _ in DEMO_ACCOUNTS]
