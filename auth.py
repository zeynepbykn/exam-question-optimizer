import re

from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError


password_hasher = PasswordHasher()
dummy_password_hash = password_hasher.hash("Geçersiz kullanıcı için kontrol")


def normalize_username(username: str) -> str:
    username = username.strip().lower()
    if not re.fullmatch(r"[a-z0-9_]{3,40}", username):
        raise ValueError("Kullanıcı adı 3–40 karakter olmalı, a–z, 0–9 veya _ içermeli.")
    return username


def hash_password(password: str) -> str:
    if not 8 <= len(password) <= 128:
        raise ValueError("Parola 8–128 karakter uzunluğunda olmalı.")
    return password_hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    if not 1 <= len(password) <= 128:
        return False
    try:
        return password_hasher.verify(password_hash, password)
    except (VerificationError, InvalidHashError):
        return False
