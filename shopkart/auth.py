"""User registration and login."""
import hashlib
import hmac
import os
import secrets

from shopkart.db import get_connection

TOKENS = {}


def hash_password(password, salt=None):
    salt = salt or os.urandom(16).hex()
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode(), bytes.fromhex(salt), 100_000
    )
    return f"{salt}${digest.hex()}"


def verify_password(password, stored):
    salt, _ = stored.split("$")
    return hmac.compare_digest(hash_password(password, salt), stored)


def register(email, password):
    conn = get_connection()
    conn.execute(
        "INSERT INTO users (email, password_hash) VALUES (?, ?)",
        (email, hash_password(password)),
    )
    conn.commit()
    conn.close()


def login(email, password):
    conn = get_connection()
    row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    conn.close()
    if row and verify_password(password, row["password_hash"]):
        token = secrets.token_hex(16)
        TOKENS[token] = row["id"]
        return token
    return None


def user_for_token(token):
    return TOKENS.get(token)
