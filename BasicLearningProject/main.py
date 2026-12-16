from cli.menu import LibraryCLI
from services.library_service import LibraryService
from storage.csv_storage import CSVStorage


def main():
    book_storage = CSVStorage(
        "data/books.csv",
        ["book_id", "title", "author", "publisher", "price", "total_qty", "available_qty"],
    )
    user_storage = CSVStorage("data/users.csv", ["user_id", "name", "password", "role"])
    issue_storage = CSVStorage(
        "data/issued_books.csv", ["issue_id", "book_id", "user_id", "issued_date"]
    )

    service = LibraryService(book_storage, user_storage, issue_storage)
    LibraryCLI(service).start()


if __name__ == "__main__":
    main()
