import uuid

from fastapi import HTTPException

from backend.db_models import BookDB

MAX_BOOKS = {"student": 3, "admin": 10}


def new_id() -> str:
    """Return a new UUID string for books and issue records."""
    return str(uuid.uuid4())


def normalize_id(value: str) -> str | None:
    """Return the canonical UUID string, or None if the value is not a UUID."""
    try:
        return str(uuid.UUID(str(value)))
    except (ValueError, AttributeError, TypeError):
        return None


def get_book_or_404(db, book_id):
    normalized = normalize_id(book_id)
    book = db.get(BookDB, normalized) if normalized else None
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


def get_book_for_update_or_404(db, book_id):
    """Load a book and lock its row until this transaction commits or rolls back."""
    normalized = normalize_id(book_id)
    book = None
    if normalized:
        book = (
            db.query(BookDB)
            .filter(BookDB.book_id == normalized)
            .with_for_update()
            .first()
        )
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book
