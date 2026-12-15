import hashlib
import hmac
import os

_ITERASI = 120_000

def hash_password(password):
    salt = os.urandom(16)
    h = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, _ITERASI)
    return f"pbkdf2${salt.hex()}${h.hex()}"

def verifikasi_password(password, tersimpan):
    try:
        _, salt_hex, hash_hex = tersimpan.split("$")
        salt = bytes.fromhex(salt_hex)
        harapan = bytes.fromhex(hash_hex)
    except ValueError:
        return False
    h = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, _ITERASI)
    return hmac.compare_digest(h, harapan)
