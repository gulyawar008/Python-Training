import uuid
from pathlib import Path
from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.api.routers import books as books_router
from app.models.models import ImportJobDB
from app.services import csv_import


def test_upload_books_csv_success(
    admin_client: TestClient,
    db_session: Session,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
):
    mock_worker = MagicMock()
    monkeypatch.setattr(books_router, "UPLOAD_DIR", tmp_path)
    monkeypatch.setattr(csv_import, "UPLOAD_DIR", tmp_path)
    monkeypatch.setattr(books_router, "process_csv_job", mock_worker)

    csv_content = (
        "title,author,publisher,price,total_qty\n"
        "Clean Architecture,Robert C. Martin,Pearson,39.99,3\n"
    ).encode("utf-8")

    response = admin_client.post(
        "/books/upload-csv",
        files={"file": ("books.csv", csv_content, "text/csv")},
    )

    assert response.status_code == 202
    data = response.json()
    assert data["status"] == "pending"
    assert uuid.UUID(data["job_id"])
    assert "Poll /imports/{job_id}" in data["message"]

    job = db_session.get(ImportJobDB, data["job_id"])
    assert job is not None
    assert job.filename == "books.csv"
    assert job.status == "pending"
    assert (tmp_path / f"{data['job_id']}.csv").exists()
    mock_worker.assert_called_once_with(data["job_id"])


def test_upload_books_csv_rejects_non_csv_extension(admin_client: TestClient):
    response = admin_client.post(
        "/books/upload-csv",
        files={"file": ("books.txt", b"title,author\n", "text/plain")},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Only CSV files are allowed"


def test_upload_books_csv_rejects_invalid_utf8(
    admin_client: TestClient,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
):
    monkeypatch.setattr(books_router, "UPLOAD_DIR", tmp_path)
    monkeypatch.setattr(csv_import, "UPLOAD_DIR", tmp_path)

    response = admin_client.post(
        "/books/upload-csv",
        files={"file": ("bad.csv", b"\xff\xfe\x00\x00", "text/csv")},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "CSV must be UTF-8 encoded"
    assert list(tmp_path.glob("*.csv")) == []


def test_upload_books_csv_rejects_empty_file(
    admin_client: TestClient,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
):
    monkeypatch.setattr(books_router, "UPLOAD_DIR", tmp_path)
    monkeypatch.setattr(csv_import, "UPLOAD_DIR", tmp_path)

    response = admin_client.post(
        "/books/upload-csv",
        files={"file": ("empty.csv", b"", "text/csv")},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "CSV is empty"
    assert list(tmp_path.glob("*.csv")) == []


def test_upload_books_csv_rejects_missing_columns(
    admin_client: TestClient,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
):
    monkeypatch.setattr(books_router, "UPLOAD_DIR", tmp_path)
    monkeypatch.setattr(csv_import, "UPLOAD_DIR", tmp_path)

    response = admin_client.post(
        "/books/upload-csv",
        files={"file": ("missing.csv", b"title,author\nBook A,Author A\n", "text/csv")},
    )

    assert response.status_code == 400
    assert "CSV must include columns:" in response.json()["detail"]
    assert list(tmp_path.glob("*.csv")) == []


def test_upload_books_csv_forbidden_for_student(student_client: TestClient):
    response = student_client.post(
        "/books/upload-csv",
        files={"file": ("books.csv", b"title,author,publisher,price,total_qty\n", "text/csv")},
    )

    assert response.status_code == 403
    assert response.json()["detail"] == "Admin only"


def test_upload_books_csv_unauthorized(client: TestClient):
    response = client.post(
        "/books/upload-csv",
        files={"file": ("books.csv", b"title,author,publisher,price,total_qty\n", "text/csv")},
    )

    assert response.status_code in (401, 403)
