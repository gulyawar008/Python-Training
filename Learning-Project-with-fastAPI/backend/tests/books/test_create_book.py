import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.models.models import BookDB


def test_create_book_success(
    admin_client: TestClient,
    db_session: Session,
    valid_book_payload: dict,
):
    payload = {
        **valid_book_payload,
        "title": "  Fluent Python  ",
        "author": "  Luciano Ramalho  ",
        "publisher": "  O'Reilly  ",
    }

    response = admin_client.post("/books/", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert uuid.UUID(data["book_id"])  # valid UUID
    assert data["title"] == "Fluent Python"
    assert data["author"] == "Luciano Ramalho"
    assert data["publisher"] == "O'Reilly"
    assert data["price"] == 49.99
    assert data["total_qty"] == 4
    assert data["available_qty"] == 4

    saved = db_session.get(BookDB, data["book_id"])
    assert saved is not None
    assert saved.title == "Fluent Python"


@pytest.mark.parametrize(
    "override",
    [
        {"title": "   "},
        {"author": ""},
        {"publisher": " "},
        {"price": 0},
        {"price": -10.5},
        {"total_qty": 0},
        {"total_qty": -3},
    ],
)
def test_create_book_validation_error(
    admin_client: TestClient,
    valid_book_payload: dict,
    override: dict,
):
    response = admin_client.post("/books/", json={**valid_book_payload, **override})

    assert response.status_code == 422
    body = response.json()
    assert body["message"] == "Validation failed"
    assert len(body["errors"]) >= 1


def test_create_book_missing_fields(admin_client: TestClient):
    response = admin_client.post("/books/", json={"title": "Incomplete"})

    assert response.status_code == 422
    body = response.json()
    assert body["message"] == "Validation failed"
    missing_fields = {err["field"] for err in body["errors"]}
    assert {"author", "publisher", "price", "total_qty"}.issubset(missing_fields)


def test_create_book_forbidden_for_student(
    student_client: TestClient,
    valid_book_payload: dict,
):
    response = student_client.post("/books/", json=valid_book_payload)

    assert response.status_code == 403
    assert response.json()["detail"] == "Admin only"


def test_create_book_unauthorized(client: TestClient, valid_book_payload: dict):
    response = client.post("/books/", json=valid_book_payload)

    assert response.status_code in (401, 403)
