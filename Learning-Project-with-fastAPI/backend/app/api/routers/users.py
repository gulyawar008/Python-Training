from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.models.models import IssueRecordDB, RefreshTokenDB, UserDB
from app.services.helpers import new_id
from app.schemas.schemas import IssueResponse, LoginRequest, RefreshRequest, TokenResponse
from app.core.database import get_db
from app.core.security import (
    create_access_token,
    create_refresh_token,
    hash_refresh_token,
    refresh_token_expiry,
    verify_password,
)

router = APIRouter(tags=["users"])


def _issue_token_pair(db: Session, user: UserDB) -> dict:
    token_id = new_id()
    access_token = create_access_token(user.user_id, user.role, token_id)
    refresh_token = create_refresh_token()
    db.add(RefreshTokenDB(
        token_id=token_id,
        user_id=user.user_id,
        token_hash=hash_refresh_token(refresh_token),
        expires_at=refresh_token_expiry(),
        revoked=False,
    ))
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
    }


def _get_refresh_token_row(db: Session, refresh_token: str) -> RefreshTokenDB:
    row = (
        db.query(RefreshTokenDB)
        .filter(RefreshTokenDB.token_hash == hash_refresh_token(refresh_token))
        .with_for_update()
        .first()
    )
    if row is None or row.revoked or row.expires_at <= datetime.now(timezone.utc):
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    return row


@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    user = db.get(UserDB, data.user_id.upper())
    if user is None or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid user ID or password")
    tokens = _issue_token_pair(db, user)
    db.commit()
    return tokens


@router.post("/refresh", response_model=TokenResponse)
def refresh(data: RefreshRequest, db: Session = Depends(get_db)):
    row = _get_refresh_token_row(db, data.refresh_token)
    user = db.get(UserDB, row.user_id)
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    row.revoked = True
    tokens = _issue_token_pair(db, user)
    db.commit()
    return tokens


@router.post("/logout")
def logout(data: RefreshRequest, db: Session = Depends(get_db)):
    row = (
        db.query(RefreshTokenDB)
        .filter(RefreshTokenDB.token_hash == hash_refresh_token(data.refresh_token))
        .with_for_update()
        .first()
    )
    if row is None:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    row.revoked = True
    db.commit()
    return {"message": "Logged out"}


@router.get("/users/{user_id}/issues", response_model=list[IssueResponse])
def my_issues(
    user_id: str,
    current_user: UserDB = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != "admin" and current_user.user_id != user_id.upper():
        raise HTTPException(status_code=403, detail="You can only view your own issues")
    return (
        db.query(IssueRecordDB)
        .filter_by(user_id=user_id.upper())
        .order_by(IssueRecordDB.issued_date, IssueRecordDB.issue_id)
        .all()
    )
