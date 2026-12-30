import pytest


@pytest.fixture()
def valid_book_payload() -> dict:
    """Return a fresh valid payload for book create/update requests."""
    return {
        "title": "Designing Data-Intensive Applications",
        "author": "Martin Kleppmann",
        "publisher": "O'Reilly Media",
        "price": 49.99,
        "total_qty": 4,
    }
