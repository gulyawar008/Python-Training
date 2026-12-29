from math import ceil

from fastapi import APIRouter, BackgroundTasks, Depends, File, HTTPException, Query, UploadFile
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, require_admin
from app.services.csv_import import (
    REQUIRED_COLUMNS,
    UPLOAD_DIR,
    ensure_upload_dir,
    new_job_record,
    process_csv_job,
    read_csv_headers,
    save_upload_in_chunks,
)
from app.models.models import BookDB, UserDB
from app.services.helpers import get_book_for_update_or_404, get_book_or_404, new_id
from app.schemas.schemas import BookCreate, BookListResponse, BookResponse, BookUpdate, ImportJobAccepted
from app.core.database import get_db

router = APIRouter(prefix="/books", tags=["books"])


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


@router.post("/upload-csv", response_model=ImportJobAccepted, status_code=202)
async def upload_books_csv(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    admin: UserDB = Depends(require_admin),
    db: Session = Depends(get_db),
):
    """
    Accept a CSV quickly, then import it in the background.

    The browser gets a job_id immediately. A worker then reads the file
    from disk and inserts books in chunks of 500.
    """
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed")

    ensure_upload_dir()
    job = new_job_record(admin.user_id, file.filename, UPLOAD_DIR / "pending.csv")
    file_path = UPLOAD_DIR / f"{job.job_id}.csv"
    job.file_path = str(file_path)

    try:
        await save_upload_in_chunks(file, file_path)
        headers = read_csv_headers(file_path)
    except UnicodeDecodeError:
        if file_path.exists():
            file_path.unlink()
        raise HTTPException(status_code=400, detail="CSV must be UTF-8 encoded")
    except ValueError as exc:
        if file_path.exists():
            file_path.unlink()
        raise HTTPException(status_code=400, detail=str(exc))

    if not REQUIRED_COLUMNS.issubset(set(headers)):
        file_path.unlink()
        raise HTTPException(
            status_code=400,
            detail=f"CSV must include columns: {', '.join(sorted(REQUIRED_COLUMNS))}",
        )

    db.add(job)
    db.commit()

    # Runs after this response is sent, so the upload request stays short.
    background_tasks.add_task(process_csv_job, job.job_id)

    return {
        "job_id": job.job_id,
        "status": "pending",
        "message": "Import accepted. Poll /imports/{job_id} for status.",
    }


@router.get("/", response_model=BookListResponse)
def get_books(
    search: str | None = None,
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=20, ge=1, le=100),
    current_user: UserDB = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    query = db.query(BookDB)
    if search:
        like = f"%{search}%"
        query = query.filter(BookDB.title.ilike(like) | BookDB.author.ilike(like))

    query = query.order_by(BookDB.title, BookDB.book_id)
    total = query.count()
    pages = ceil(total / limit) if total else 0
    items = query.offset((page - 1) * limit).limit(limit).all()

    return {
        "items": items,
        "page": page,
        "limit": limit,
        "total": total,
        "pages": pages,
    }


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
