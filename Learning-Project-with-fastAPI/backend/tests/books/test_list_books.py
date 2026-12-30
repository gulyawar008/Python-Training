import pytest
from fastapi.testclient import TestClient


def test_get_books_empty(student_client: TestClient):
    response = student_client.get("/books/")

    assert response.status_code == 200
    assert response.json() == {
        "items": [],
        "page": 1,
        "limit": 20,
        "total": 0,
        "pages": 0,
    }


def test_get_books_pagination_and_ordering(student_client: TestClient, make_book):
    make_book(title="Zero to One", author="Peter Thiel")
    make_book(title="Algorithms", author="CLRS")
    make_book(title="Refactoring", author="Martin Fowler")

    page_1 = student_client.get("/books/", params={"page": 1, "limit": 2})
    assert page_1.status_code == 200
    body_1 = page_1.json()
    assert body_1["total"] == 3
    assert body_1["pages"] == 2
    assert body_1["page"] == 1
    assert body_1["limit"] == 2
    assert [b["title"] for b in body_1["items"]] == ["Algorithms", "Refactoring"]

    page_2 = student_client.get("/books/", params={"page": 2, "limit": 2})
    assert page_2.status_code == 200
    assert [b["title"] for b in page_2.json()["items"]] == ["Zero to One"]


def test_get_books_search_by_title_and_author(student_client: TestClient, make_book):
    make_book(title="FastAPI Mastery", author="Jane Doe")
    make_book(title="Database Internals", author="Alex Petrov")

    by_title = student_client.get("/books/", params={"search": "fastapi"})
    assert by_title.status_code == 200
    assert [b["title"] for b in by_title.json()["items"]] == ["FastAPI Mastery"]

    by_author = student_client.get("/books/", params={"search": "PETROV"})
    assert by_author.status_code == 200
    assert [b["title"] for b in by_author.json()["items"]] == ["Database Internals"]


@pytest.mark.parametrize("params", [{"page": 0}, {"limit": 0}, {"limit": 101}])
def test_get_books_invalid_pagination(student_client: TestClient, params: dict):
    response = student_client.get("/books/", params=params)

    assert response.status_code == 422


def test_get_books_unauthorized(client: TestClient):
    response = client.get("/books/")

    assert response.status_code in (401, 403)
