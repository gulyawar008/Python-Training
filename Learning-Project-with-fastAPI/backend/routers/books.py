import csv
import io

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from pydantic import ValidationError
from sqlalchemy import insert
from sqlalchemy.orm import Session

from backend.auth import get_current_user, require_admin
from backend.db_models import BookDB, UserDB
from backend.helpers import get_book_for_update_or_404, get_book_or_404, new_id
from backend.schemas import BookCreate, BookResponse, BookUpdate, CsvUploadResponse
from utils.db import get_db

router = APIRouter(prefix="/books", tags=["books"])

# Auto-switch: loop for small files, chunked batch for larger ones
BATCH_THRESHOLD = 1000
CHUNK_SIZE = 500


def _chunks(items: list, size: int):
    """Yield successive pieces of `items` with length `size`."""
    for i in range(0, len(items), size):
        yield items[i : i + size]


@router.post("/", response_model=BookResponse, status_code=201)
def create_book(
    book: BookCreate,
    admin: UserDB = Depends(require_admin),
    db: Session = Depends(get_db),
):
    new_book = BookDB(
        book_id=new_id(), title=book.title, author=book.author,
        publisher=book.publisher, price=book.price,
        total_qty=book.total_qty, available_qty=book.total_qty,
    )
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book


@router.post("/upload-csv", response_model=CsvUploadResponse)
async def upload_books_csv(
    file: UploadFile = File(...),
    admin: UserDB = Depends(require_admin),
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
    required_columns = {"title", "author", "publisher", "price", "total_qty"}
    if reader.fieldnames is None:
        raise HTTPException(
            status_code=400,
            detail=f"CSV must include columns: {', '.join(sorted(required_columns))}",
        )
    reader.fieldnames = [name.strip() for name in reader.fieldnames]
    if not required_columns.issubset(set(reader.fieldnames)):
        raise HTTPException(
            status_code=400,
            detail=f"CSV must include columns: {', '.join(sorted(required_columns))}",
        )

    valid_rows: list[dict] = []
    created: list[str] = []
    errors: list[dict] = []
    # Step 1: validate every row first (same rules for both insert modes)
    for row_num, row in enumerate(reader, start=2):
        if not any(isinstance(value, str) and value.strip() for value in row.values()):
            if None not in row:
                continue
        if None in row:
            errors.append({"row": row_num, "error": "Row has too many columns"})
            continue

        try:
            data = {col: (row.get(col) or "").strip() for col in required_columns}
            book = BookCreate(**data)
        except ValidationError as exc:
            err = exc.errors()[0]
            field = err["loc"][0] if err.get("loc") else "row"
            errors.append({"row": row_num, "error": f"{field}: {err['msg']}"})
            continue

        book_id = new_id()
        valid_rows.append({
            "book_id": book_id,
            "title": book.title,
            "author": book.author,
            "publisher": book.publisher,
            "price": book.price,
            "total_qty": book.total_qty,
            "available_qty": book.total_qty,
        })
        created.append(book_id)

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


@router.get("/", response_model=list[BookResponse])
def get_books(
    search: str | None = None,
    current_user: UserDB = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    query = db.query(BookDB)
    if search:
        like = f"%{search}%"
        query = query.filter(BookDB.title.ilike(like) | BookDB.author.ilike(like))
    return query.order_by(BookDB.title, BookDB.book_id).all()


@router.get("/{book_id}", response_model=BookResponse)
def get_book(
    book_id: str,
    current_user: UserDB = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return get_book_or_404(db, book_id)


@router.put("/{book_id}", response_model=BookResponse)
def update_book(
    book_id: str,
    data: BookUpdate,
    admin: UserDB = Depends(require_admin),
    db: Session = Depends(get_db),
):
    book = get_book_for_update_or_404(db, book_id)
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


@router.delete("/{book_id}", response_model=BookResponse)
def delete_book(
    book_id: str,
    admin: UserDB = Depends(require_admin),
    db: Session = Depends(get_db),
):
    book = get_book_for_update_or_404(db, book_id)
    if book.total_qty != book.available_qty:
        raise HTTPException(status_code=400, detail="Book has active issues")
    result = BookResponse.model_validate(book)
    db.delete(book)
    db.commit()
    return result
