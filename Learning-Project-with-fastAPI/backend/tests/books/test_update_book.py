import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


def test_update_book_success_recalculates_available_qty(
    admin_client: TestClient,
    db_session: Session,
    make_book,
):
    book = make_book(title="Old Title", total_qty=5, available_qty=3)  # 2 issued
    payload = {
        "title": "  New Title  ",
        "author": "New Author",
        "publisher": "New Publisher",
        "price": 60.0,
        "total_qty": 7,
    }

    response = admin_client.put(f"/books/{book.book_id}", json=payload)

    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "New Title"
    assert data["author"] == "New Author"
    assert data["publisher"] == "New Publisher"
    assert data["price"] == 60.0
    assert data["total_qty"] == 7
    assert data["available_qty"] == 5  # 7 - 2 issued

    db_session.refresh(book)
    assert book.title == "New Title"
    assert book.available_qty == 5


def test_update_book_rejects_total_qty_below_issued(
    admin_client: TestClient,
    make_book,
    valid_book_payload: dict,
):
    book = make_book(total_qty=5, available_qty=2)  # 3 issued

    response = admin_client.put(
        f"/books/{book.book_id}",
        json={**valid_book_payload, "total_qty": 2},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "3 copies are currently issued"


@pytest.mark.parametrize("book_id", [str(uuid.uuid4()), "invalid-uuid"])
def test_update_book_not_found(
    admin_client: TestClient,
    book_id: str,
    valid_book_payload: dict,
):
    response = admin_client.put(f"/books/{book_id}", json=valid_book_payload)

    assert response.status_code == 404
    assert response.json()["detail"] == "Book not found"


def test_update_book_validation_error(
    admin_client: TestClient,
    make_book,
    valid_book_payload: dict,
):
    book = make_book()

    response = admin_client.put(
        f"/books/{book.book_id}",
        json={**valid_book_payload, "price": -5},
    )

    assert response.status_code == 422
    assert response.json()["message"] == "Validation failed"


def test_update_book_forbidden_for_student(
    student_client: TestClient,
    make_book,
    valid_book_payload: dict,
):
    book = make_book()

    response = student_client.put(f"/books/{book.book_id}", json=valid_book_payload)

    assert response.status_code == 403
    assert response.json()["detail"] == "Admin only"


def test_update_book_unauthorized(
    client: TestClient,
    make_book,
    valid_book_payload: dict,
):
    book = make_book()

    response = client.put(f"/books/{book.book_id}", json=valid_book_payload)

    assert response.status_code in (401, 403)
