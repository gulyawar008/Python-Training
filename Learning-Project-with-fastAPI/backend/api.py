import csv
import io
from datetime import date

from fastapi import Depends, FastAPI, File, HTTPException, UploadFile
from pydantic import ValidationError
from sqlalchemy import insert
from sqlalchemy.orm import Session

from backend.db_models import BookDB, IssueRecordDB, UserDB
from backend.schemas import (
    BookCreate, BookResponse, BookUpdate, CsvUploadResponse, IssueRequest, IssueResponse,
    LoginRequest, UserResponse,
)
from utils.db import Base, engine, get_db
from utils.security import verify_password

Base.metadata.create_all(bind=engine)

app = FastAPI()

MAX_BOOKS = {"student": 3, "admin": 10}
# Auto-switch: loop for small files, chunked batch for larger ones
BATCH_THRESHOLD = 1000
CHUNK_SIZE = 500


def _chunks(items: list, size: int):
    """Yield successive pieces of `items` with length `size`."""
    for i in range(0, len(items), size):
        yield items[i : i + size]



def get_book_or_404(db, book_id):
    book = db.get(BookDB, book_id.upper())
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


def next_issue_id(db):
    biggest = 0
    for (issue_id,) in db.query(IssueRecordDB.issue_id).all():
        biggest = max(biggest, int(issue_id.replace("ISS", "")))
    return f"ISS{biggest + 1:03d}"


# ---------- books ----------

@app.get("/")
def root():
    return {"message": "Welcome to the Library API"}

@app.post("/books/", response_model=BookResponse, status_code=201)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    # book_id is already uppercased by BookCreate validators
    if db.get(BookDB, book.book_id):
        raise HTTPException(status_code=400, detail="Book ID already exists")
    new_book = BookDB(
        book_id=book.book_id, title=book.title, author=book.author,
        publisher=book.publisher, price=book.price,
        total_qty=book.total_qty, available_qty=book.total_qty,
    )
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book


@app.post("/books/upload-csv", response_model=CsvUploadResponse)
async def upload_books_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    """
    Upload a CSV of books.

    Validation is always per-row. Insert strategy is chosen automatically:
    - <= 1000 valid rows → simple loop (db.add)
    - > 1000 valid rows  → chunked batch insert
    """
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed")

    raw = await file.read()
    try:
        # utf-8-sig strips a BOM if Excel saved the file
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="CSV must be UTF-8 encoded")

    reader = csv.DictReader(io.StringIO(text))
    required_columns = {"book_id", "title", "author", "publisher", "price", "total_qty"}
    if reader.fieldnames is None or not required_columns.issubset(set(reader.fieldnames)):
        raise HTTPException(
            status_code=400,
            detail=f"CSV must include columns: {', '.join(sorted(required_columns))}",
        )

    valid_rows: list[dict] = []
    created: list[str] = []
    errors: list[dict] = []
    seen_in_file: set[str] = set()

    # Step 1: validate every row first (same rules for both insert modes)
    for row_num, row in enumerate(reader, start=2):
        if not any((value or "").strip() for value in row.values()):
            continue

        try:
            data = {col: (row.get(col) or "").strip() for col in required_columns}
            book = BookCreate(**data)
        except ValidationError as exc:
            errors.append({"row": row_num, "error": exc.errors()[0]["msg"]})
            continue

        if book.book_id in seen_in_file:
            errors.append({"row": row_num, "error": f"Duplicate book_id in CSV: {book.book_id}"})
            continue
        seen_in_file.add(book.book_id)

        if db.get(BookDB, book.book_id):
            errors.append({"row": row_num, "error": f"Book ID already exists: {book.book_id}"})
            continue

        valid_rows.append({
            "book_id": book.book_id,
            "title": book.title,
            "author": book.author,
            "publisher": book.publisher,
            "price": book.price,
            "total_qty": book.total_qty,
            "available_qty": book.total_qty,
        })
        created.append(book.book_id)

    # Step 2: pick insert strategy by valid row count
    if len(valid_rows) <= BATCH_THRESHOLD:
        insert_mode = "loop"
        for row_data in valid_rows:
            db.add(BookDB(**row_data))
        db.commit()
    else:
        insert_mode = "batch"
        for chunk in _chunks(valid_rows, CHUNK_SIZE):
            db.execute(insert(BookDB), chunk)
            db.commit()

    return {
        "created_count": len(created),
        "error_count": len(errors),
        "created": created,
        "errors": errors,
        "insert_mode": insert_mode,
    }


@app.get("/books/", response_model=list[BookResponse])
def get_books(search: str | None = None, db: Session = Depends(get_db)):
    query = db.query(BookDB)
    if search:
        like = f"%{search}%"
        query = query.filter(BookDB.title.ilike(like) | BookDB.author.ilike(like))
    return query.order_by(BookDB.book_id).all()


@app.get("/books/{book_id}", response_model=BookResponse)
def get_book(book_id: str, db: Session = Depends(get_db)):
    return get_book_or_404(db, book_id)


@app.put("/books/{book_id}", response_model=BookResponse)
def update_book(book_id: str, data: BookUpdate, db: Session = Depends(get_db)):
    book = get_book_or_404(db, book_id)
    issued = book.total_qty - book.available_qty
    if data.total_qty < issued:
        raise HTTPException(status_code=400, detail=f"{issued} copies are currently issued")
    book.title, book.author, book.publisher = data.title, data.author, data.publisher
    book.price = data.price
    book.total_qty = data.total_qty
    book.available_qty = data.total_qty - issued
    db.commit()
    db.refresh(book)
    return book


@app.delete("/books/{book_id}", response_model=BookResponse)
def delete_book(book_id: str, db: Session = Depends(get_db)):
    book = get_book_or_404(db, book_id)
    if book.total_qty != book.available_qty:
        raise HTTPException(status_code=400, detail="Book has active issues")
    result = BookResponse.model_validate(book)
    db.delete(book)
    db.commit()
    return result


# ---------- users ----------
@app.post("/login", response_model=UserResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    user = db.get(UserDB, data.user_id.upper())
    if user is None or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid user ID or password")
    return user


# ---------- issue / return ----------
@app.post("/issues/", response_model=IssueResponse, status_code=201)
def issue_book(data: IssueRequest, db: Session = Depends(get_db)):
    user = db.get(UserDB, data.user_id.upper())
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    book = get_book_or_404(db, data.book_id)

    if book.available_qty <= 0:
        raise HTTPException(status_code=400, detail="No copies available right now")
    limit = MAX_BOOKS.get(user.role, 3)
    count = db.query(IssueRecordDB).filter_by(user_id=user.user_id).count()
    if count >= limit:
        raise HTTPException(status_code=400, detail=f"Limit reached ({limit} books)")
    if db.query(IssueRecordDB).filter_by(user_id=user.user_id, book_id=book.book_id).first():
        raise HTTPException(status_code=400, detail="User already has this book")

    record = IssueRecordDB(
        issue_id=next_issue_id(db), book_id=book.book_id,
        user_id=user.user_id, issued_date=date.today(),
    )
    book.available_qty -= 1
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@app.post("/issues/{issue_id}/return")
def return_book(issue_id: str, user_id: str, db: Session = Depends(get_db)):
    user = db.get(UserDB, user_id.upper())
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    record = db.get(IssueRecordDB, issue_id.upper())
    if record is None:
        raise HTTPException(status_code=404, detail="Issue ID not found")
    if record.user_id != user.user_id and user.role != "admin":
        raise HTTPException(status_code=403, detail="This is not your issue record")

    book = db.get(BookDB, record.book_id)
    if book.available_qty < book.total_qty:
        book.available_qty += 1
    db.delete(record)
    db.commit()
    return {"message": "Book returned"}


@app.get("/users/{user_id}/issues", response_model=list[IssueResponse])
def my_issues(user_id: str, db: Session = Depends(get_db)):
    return db.query(IssueRecordDB).filter_by(user_id=user_id.upper()).order_by(IssueRecordDB.issue_id).all()
