from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.models.models import IssueRecordDB, UserDB
from app.services.helpers import MAX_BOOKS, get_book_for_update_or_404, new_id, normalize_id
from app.schemas.schemas import IssueRequest, IssueResponse
from app.core.database import get_db

router = APIRouter(prefix="/issues", tags=["issues"])


@router.post("/", response_model=IssueResponse, status_code=201)
def issue_book(
    data: IssueRequest,
    current_user: UserDB = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    book = get_book_for_update_or_404(db, data.book_id)

    if book.available_qty <= 0:
        raise HTTPException(status_code=400, detail="No copies available right now")
    limit = MAX_BOOKS.get(current_user.role, 3)
    count = db.query(IssueRecordDB).filter_by(user_id=current_user.user_id).count()
    if count >= limit:
        raise HTTPException(status_code=400, detail=f"Limit reached ({limit} books)")
    if db.query(IssueRecordDB).filter_by(user_id=current_user.user_id, book_id=book.book_id).first():
        raise HTTPException(status_code=400, detail="User already has this book")

    record = IssueRecordDB(
        issue_id=new_id(), book_id=book.book_id,
        user_id=current_user.user_id, issued_date=date.today(),
    )
    book.available_qty -= 1
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.post("/{issue_id}/return")
def return_book(
    issue_id: str,
    current_user: UserDB = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    normalized_issue_id = normalize_id(issue_id)
    record = db.get(IssueRecordDB, normalized_issue_id) if normalized_issue_id else None
    if record is None:
        raise HTTPException(status_code=404, detail="Issue ID not found")

    # Lock the book first, then the issue row, so delete/issue/return wait in the same order.
    book = get_book_for_update_or_404(db, record.book_id)
    record = (
        db.query(IssueRecordDB)
        .filter(IssueRecordDB.issue_id == normalized_issue_id)
        .with_for_update()
        .first()
    )
    if record is None:
        raise HTTPException(status_code=404, detail="Issue ID not found")
    if record.user_id != current_user.user_id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="This is not your issue record")

    if book.available_qty < book.total_qty:
        book.available_qty += 1
    db.delete(record)
    db.commit()
    return {"message": "Book returned"}
