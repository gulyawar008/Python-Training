import json

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import require_admin
from app.models.models import ImportJobDB, UserDB
from app.services.helpers import normalize_id
from app.schemas.schemas import ImportJobResponse
from app.core.database import get_db

router = APIRouter(prefix="/imports", tags=["imports"])


def _job_to_response(job: ImportJobDB) -> dict:
    errors = []
    if job.errors_json:
        errors = json.loads(job.errors_json)
    return {
        "job_id": job.job_id,
        "filename": job.filename,
        "status": job.status,
        "created_count": job.created_count,
        "error_count": job.error_count,
        "errors": errors,
        "message": job.message,
    }


@router.get("/", response_model=list[ImportJobResponse])
def list_import_jobs(
    admin: UserDB = Depends(require_admin),
    db: Session = Depends(get_db),
):
    jobs = (
        db.query(ImportJobDB)
        .filter(ImportJobDB.user_id == admin.user_id)
        .order_by(ImportJobDB.created_at.desc())
        .limit(10)
        .all()
    )
    return [_job_to_response(job) for job in jobs]


@router.get("/{job_id}", response_model=ImportJobResponse)
def get_import_job(
    job_id: str,
    admin: UserDB = Depends(require_admin),
    db: Session = Depends(get_db),
):
    normalized = normalize_id(job_id)
    job = db.get(ImportJobDB, normalized) if normalized else None
    if job is None or job.user_id != admin.user_id:
        raise HTTPException(status_code=404, detail="Import job not found")
    return _job_to_response(job)
