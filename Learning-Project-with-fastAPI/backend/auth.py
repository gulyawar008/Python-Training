import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from backend.db_models import UserDB
from utils.db import get_db
from utils.security import decode_and_verify_jwt

bearer = HTTPBearer(bearerFormat="JWT")


def _unauthorized(detail: str) -> HTTPException:
    return HTTPException(
        status_code=401,
        detail=detail,
        headers={"WWW-Authenticate": "Bearer"},
    )


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer),
    db: Session = Depends(get_db),
) -> UserDB:
    """Read the Bearer token, verify it, and return the user it belongs to."""
    try:
        payload = decode_and_verify_jwt(credentials.credentials)
    except jwt.ExpiredSignatureError:
        raise _unauthorized("Token expired")
    except jwt.InvalidTokenError:
        raise _unauthorized("Invalid token")

    user_id = payload.get("sub")
    user = db.get(UserDB, user_id) if user_id else None
    if user is None:
        raise _unauthorized("Invalid token")
    return user


def require_admin(current_user: UserDB = Depends(get_current_user)) -> UserDB:
    """Allow the route only when the logged-in user is an admin."""
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin only")
    return current_user
