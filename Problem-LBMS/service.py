from __future__ import annotations

from collections.abc import Iterator
from datetime import date, timedelta
from pathlib import Path

from auth_utils import generate_book_id, hash_password, is_strong_password
from decorators import audit_log, require_role
from exceptions import (
    AuthError,
    BookAlreadyIssuedError,
    BookNotFoundError,
    BorrowLimitError,
    UserNotFoundError,
    ValidationError,
)
from models import BaseUser, Book, IssueRecord, LibraryCatalog, create_user
from storage import BaseRepository


class LibraryService:
    def __init__(self, repo: BaseRepository, default_loan_days: int = 14, fine_per_day: float = 5.0) -> None:
        self._repo = repo
        self._loan_days = default_loan_days
        self._fine_per_day = fine_per_day
        self._catalog = LibraryCatalog(self._repo.load_books())
        self._users: dict[str, BaseUser] = self._repo.load_users()
        self._issues: list[IssueRecord] = self._repo.load_issues()

    @property
    def fine_per_day(self) -> float:
        return self._fine_per_day

    def authenticate(self, user_id: str, password: str) -> BaseUser:
        user = self._users.get(user_id.strip())
        if user is None or not user.verify_password(password):
            raise AuthError("Invalid user ID or password.")
        return user

    @audit_log("add_book")
    @require_role("admin")
    def add_book(
        self, actor: BaseUser, title: str, author: str, publisher: str, price: float, total_qty: int
    ) -> Book:
        book_id = generate_book_id(title)
        if not book_id:
            raise ValidationError("Book title cannot be empty.")
        if book_id in self._catalog:
            raise ValidationError(f"Book '{book_id}' already exists.")

        book = Book(book_id, title, author, publisher, price, total_qty)
        self._catalog.add(book)
        self._repo.save_books(self._catalog)
        return book

    @audit_log("update_book_stock")
    @require_role("admin")
    def update_book_stock(self, actor: BaseUser, book_id: str, new_total_qty: int) -> Book:
        book = self._catalog.get(book_id.strip().upper())
        book.update_total_qty(new_total_qty)
        self._repo.save_books(self._catalog)
        return book

    @audit_log("delete_book")
    @require_role("admin")
    def delete_book(self, actor: BaseUser, book_id: str) -> str:
        bid = book_id.strip().upper()
        if bid not in self._catalog:
            raise BookNotFoundError(f"Book '{bid}' not found.")
        if any(rec.is_active() and rec.book_id == bid for rec in self._issues):
            raise BookAlreadyIssuedError(f"Cannot delete '{bid}'; at least one copy is currently issued.")

        self._catalog.remove(bid)
        self._repo.save_books(self._catalog)
        return bid

    @audit_log("add_user")
    @require_role("admin")
    def add_user(self, actor: BaseUser, user_id: str, name: str, password: str, role: str) -> BaseUser:
        uid = user_id.strip()
        if uid in self._users:
            raise ValidationError(f"User ID '{uid}' already exists.")
        if not is_strong_password(password):
            raise ValidationError(
                "Password must be >=8 chars with uppercase, lowercase, digit, and special character (@#$%^&*!)."
            )

        user = create_user(uid, name, hash_password(password), role)
        self._users[user.user_id] = user
        self._repo.save_users(self._users.values())
        return user

    @audit_log("delete_user")
    @require_role("admin")
    def delete_user(self, actor: BaseUser, user_id: str) -> str:
        uid = user_id.strip()
        if uid not in self._users:
            raise UserNotFoundError(f"User '{uid}' not found.")
        if uid == actor.user_id:
            raise ValidationError("You cannot delete your own logged-in account.")
        if any(rec.is_active() and rec.user_id == uid for rec in self._issues):
            raise BookAlreadyIssuedError(f"Cannot delete user '{uid}'; they still have unreturned books.")

        del self._users[uid]
        self._repo.save_users(self._users.values())
        return uid

    @require_role("admin")
    def list_users(self, actor: BaseUser) -> list[BaseUser]:
        return list(self._users.values())

    @audit_log("borrow_book")
    @require_role("student")
    def borrow_book(self, actor: BaseUser, book_id: str, borrow_date: date | None = None) -> IssueRecord:
        bid = book_id.strip().upper()
        book = self._catalog.get(bid)

        active_for_user = [rec for rec in self._issues if rec.is_active() and rec.user_id == actor.user_id]
        if any(rec.book_id == bid for rec in active_for_user):
            raise BookAlreadyIssuedError(f"You already have an active borrow for '{bid}'.")
        if len(active_for_user) >= actor.get_max_borrow_limit():
            raise BorrowLimitError(f"Borrow limit ({actor.get_max_borrow_limit()}) reached.")

        book.decrement_stock()
        issued_on = borrow_date or date.today()
        record = IssueRecord(
            issue_id=self._next_issue_id(),
            book_id=book.book_id,
            user_id=actor.user_id,
            issued_date=issued_on,
            due_date=issued_on + timedelta(days=self._loan_days),
        )
        self._issues.append(record)
        self._repo.save_books(self._catalog)
        self._repo.save_issues(self._issues)
        return record

    @audit_log("return_book")
    @require_role("student")
    def return_book(self, actor: BaseUser, book_id: str, return_date: date | None = None) -> IssueRecord:
        bid = book_id.strip().upper()
        active_record = next(
            (rec for rec in self._issues if rec.is_active() and rec.user_id == actor.user_id and rec.book_id == bid),
            None,
        )
        if active_record is None:
            raise BookNotFoundError(f"No active borrow found for book '{bid}' under user '{actor.user_id}'.")

        book = self._catalog.get(bid)
        returned_on = return_date or date.today()
        fine = active_record.calculate_fine(rate_per_day=self._fine_per_day, return_date=returned_on)

        book.increment_stock()
        active_record.returned_date = returned_on
        active_record.fine_paid = fine

        self._repo.save_books(self._catalog)
        self._repo.save_issues(self._issues)
        return active_record

    @audit_log("export_report")
    @require_role("admin")
    def export_overdue_report(self, actor: BaseUser, out_path: Path | None = None) -> Path:
        default_dir = getattr(self._repo, "data_dir", Path("data"))
        target = out_path or (Path(default_dir) / "overdue_inventory_report.csv")
        books_map = {book.book_id: book for book in self._catalog}
        return self._repo.export_report(books_map, self._issues, target)

    def list_all_books(self) -> Iterator[Book]:
        return iter(self._catalog)

    def search_books(self, keyword: str) -> Iterator[Book]:
        return self._catalog.search(keyword)

    def get_book(self, book_id: str) -> Book:
        return self._catalog.get(book_id.strip().upper())

    def iter_active_issues(self, user_id: str | None = None) -> Iterator[IssueRecord]:
        for rec in self._issues:
            if rec.is_active() and (user_id is None or rec.user_id == user_id):
                yield rec

    def iter_overdue_records(self, on_date: date | None = None) -> Iterator[IssueRecord]:
        for rec in self._issues:
            if rec.is_overdue(on_date=on_date):
                yield rec

    def _next_issue_id(self) -> str:
        max_num = max(
            (int(rec.issue_id[3:]) for rec in self._issues if rec.issue_id.startswith("ISS") and rec.issue_id[3:].isdigit()),
            default=0,
        )
        return f"ISS{max_num + 1:03d}"
