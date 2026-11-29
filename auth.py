import hashlib
import secrets

from database import add_user, get_user


def hash_password(password, salt=None):

    if salt is None:
        salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        200000
    )

    return salt + password_hash.hex()


def verify_password(password, stored_hash):

    salt = stored_hash[:32]

    new_hash = hash_password(password, salt)

    return secrets.compare_digest(
        new_hash,
        stored_hash
    )


def signup_user(username, password):

    username = username.strip()

    if not username or len(password) < 8:
        return False

    password_hash = hash_password(password)

    return add_user(username, password_hash)


def login_user(username, password):

    user = get_user(username.strip())

    if user is None:
        return False

    return verify_password(password, user[1])