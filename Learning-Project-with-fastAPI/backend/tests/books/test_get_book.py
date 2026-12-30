import uuid

import pytest
from fastapi.testclient import TestClient


def test_get_book_success_and_uuid_normalization(student_client: TestClient, make_book):
    book = make_book(title="The Pragmatic Programmer")

    response = student_client.get(f"/books/{book.book_id.upper()}")

    assert response.status_code == 200
    data = response.json()
    assert data["book_id"] == book.book_id
    assert data["title"] == "The Pragmatic Programmer"


@pytest.mark.parametrize("book_id", [str(uuid.uuid4()), "not-a-valid-uuid"])
def test_get_book_not_found(student_client: TestClient, book_id: str):
    response = student_client.get(f"/books/{book_id}")

    assert response.status_code == 404
    assert response.json()["detail"] == "Book not found"


def test_get_book_unauthorized(client: TestClient, make_book):
    book = make_book()

    response = client.get(f"/books/{book.book_id}")

    assert response.status_code in (401, 403)
