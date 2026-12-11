import hashlib
import re

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def is_strong_password(password: str) -> bool:

    if len(password) < 8:
        return False
    if not re.search("[A-Z]", password):
        return False
    if not re.search("[a-z]", password):
        return False
    if not re.search("[0-9]", password):
        return False
    if not re.search("[@#$%^&*!]", password):
        return False

    return True


def generate_book_id(name: str) -> str:
    return name.strip().replace(" ", "_").upper()