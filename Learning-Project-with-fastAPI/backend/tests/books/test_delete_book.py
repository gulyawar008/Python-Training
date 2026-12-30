import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.models.models import BookDB


def test_delete_book_success(admin_client: TestClient, db_session: Session, make_book):
    book = make_book(title="To Be Deleted", total_qty=3, available_qty=3)

    response = admin_client.delete(f"/books/{book.book_id}")

    assert response.status_code == 200
    data = response.json()
    assert data["book_id"] == book.book_id
    assert data["title"] == "To Be Deleted"
    assert db_session.get(BookDB, book.book_id) is None


def test_delete_book_rejects_active_issues(admin_client: TestClient, make_book):
    book = make_book(total_qty=3, available_qty=2)  # 1 copy issued

    response = admin_client.delete(f"/books/{book.book_id}")

    assert response.status_code == 400
    assert response.json()["detail"] == "Book has active issues"


@pytest.mark.parametrize("book_id", [str(uuid.uuid4()), "invalid-uuid"])
def test_delete_book_not_found(admin_client: TestClient, book_id: str):
    response = admin_client.delete(f"/books/{book_id}")

    assert response.status_code == 404
    assert response.json()["detail"] == "Book not found"


def test_delete_book_forbidden_for_student(student_client: TestClient, make_book):
    book = make_book()

    response = student_client.delete(f"/books/{book.book_id}")

    assert response.status_code == 403
    assert response.json()["detail"] == "Admin only"


def test_delete_book_unauthorized(client: TestClient, make_book):
    book = make_book()

    response = client.delete(f"/books/{book.book_id}")

    assert response.status_code in (401, 403)
