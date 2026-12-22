from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.auth import get_current_user
from backend.db_models import IssueRecordDB, UserDB
from backend.schemas import IssueResponse, LoginRequest, TokenResponse
from utils.db import get_db
from utils.security import create_access_token, verify_password

router = APIRouter(tags=["users"])


@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    user = db.get(UserDB, data.user_id.upper())
    if user is None or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid user ID or password")
    token = create_access_token(user.user_id, user.role)
    return {"access_token": token, "token_type": "bearer"}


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
