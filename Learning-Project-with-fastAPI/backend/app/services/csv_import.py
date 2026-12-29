import csv
import json
from datetime import datetime, timezone
from pathlib import Path

from pydantic import ValidationError
from sqlalchemy import insert

from app.core.config import settings
from app.models.models import BookDB, ImportJobDB
from app.services.helpers import new_id
from app.schemas.schemas import BookCreate
from app.core.database import SessionLocal

UPLOAD_DIR = settings.UPLOAD_DIR
REQUIRED_COLUMNS = {"title", "author", "publisher", "price", "total_qty"}
CHUNK_SIZE = 500
MAX_STORED_ERRORS = 50
SAVE_BYTES = 1024 * 1024  # 1 MB pieces while saving the upload


def ensure_upload_dir() -> None:
    UPLOAD_DIR.mkdir(exist_ok=True)


async def save_upload_in_chunks(upload_file, dest: Path) -> None:
    """Write the uploaded file to disk in 1 MB pieces so a large CSV is not held in RAM."""
    with dest.open("wb") as out:
        while True:
            piece = await upload_file.read(SAVE_BYTES)
            if not piece:
                break
            out.write(piece)


def read_csv_headers(path: Path) -> list[str]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.reader(handle)
        header = next(reader, None)
    if not header:
        raise ValueError("CSV is empty")
    return [name.strip() for name in header]


def _insert_chunk(db, batch: list[dict]) -> None:
    if batch:
        db.execute(insert(BookDB), batch)
        db.commit()


def process_csv_job(job_id: str) -> None:
    """
    Background worker.

    Reads the saved CSV from disk, validates rows, and inserts books in chunks of 500.
    Updates job status only: running, then completed or failed.
    Uses its own DB session because the upload request has already finished.
    """
    db = SessionLocal()
    job = None
    try:
        job = db.get(ImportJobDB, job_id)
        if job is None:
            return

        job.status = "running"
        job.message = "Import is running"
        db.commit()

        created = 0
        errors: list[dict] = []
        batch: list[dict] = []
        path = Path(job.file_path)

        with path.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            reader.fieldnames = [name.strip() for name in (reader.fieldnames or [])]

            for row_num, row in enumerate(reader, start=2):
                if not any(isinstance(value, str) and value.strip() for value in row.values()):
                    if None not in row:
                        continue
                if None in row:
                    errors.append({"row": row_num, "error": "Row has too many columns"})
                    continue

                try:
                    data = {col: (row.get(col) or "").strip() for col in REQUIRED_COLUMNS}
                    book = BookCreate(**data)
                except ValidationError as exc:
                    err = exc.errors()[0]
                    field = err["loc"][0] if err.get("loc") else "row"
                    errors.append({"row": row_num, "error": f"{field}: {err['msg']}"})
                    continue

                batch.append({
                    "book_id": new_id(),
                    "title": book.title,
                    "author": book.author,
                    "publisher": book.publisher,
                    "price": book.price,
                    "total_qty": book.total_qty,
                    "available_qty": book.total_qty,
                })

                if len(batch) >= CHUNK_SIZE:
                    _insert_chunk(db, batch)
                    created += len(batch)
                    batch = []

        if batch:
            _insert_chunk(db, batch)
            created += len(batch)

        job.created_count = created
        job.error_count = len(errors)
        job.errors_json = json.dumps(errors[:MAX_STORED_ERRORS])
        job.status = "completed"
        job.message = "Import finished"
        db.commit()
    except Exception as exc:
        db.rollback()
        if job is not None:
            job = db.get(ImportJobDB, job_id)
            if job is not None:
                job.status = "failed"
                job.message = str(exc)[:400]
                db.commit()
    finally:
        db.close()
        path = UPLOAD_DIR / f"{job_id}.csv"
        if path.exists():
            path.unlink()


def new_job_record(user_id: str, filename: str, file_path: Path) -> ImportJobDB:
    return ImportJobDB(
        job_id=new_id(),
        user_id=user_id,
        filename=filename,
        file_path=str(file_path),
        status="pending",
        created_count=0,
        error_count=0,
        errors_json="[]",
        message="Import accepted",
        created_at=datetime.now(timezone.utc),
    )
