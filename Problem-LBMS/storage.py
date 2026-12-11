from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
import csv
from datetime import date
import os
from pathlib import Path

from auth_utils import hash_password
from exceptions import StorageError
from models import BaseUser, Book, IssueRecord, create_user


def stream_csv_rows(filepath: Path) -> Iterator[dict[str, str]]:
    if not filepath.exists():
        return
    try:
        with filepath.open("r", newline="", encoding="utf-8") as csv_file:
            for row in csv.DictReader(csv_file):
                yield {k: (v.strip() if v is not None else "") for k, v in row.items()}
    except OSError as exc:
        raise StorageError(f"Failed to read '{filepath}': {exc}") from exc


@contextmanager
def atomic_csv_write(filepath: Path, fieldnames: list[str]) -> Iterator[csv.DictWriter]:
    filepath.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = filepath.with_suffix(".tmp")
    try:
        with tmp_path.open("w", newline="", encoding="utf-8") as tmp_file:
            writer = csv.DictWriter(tmp_file, fieldnames=fieldnames)
            writer.writeheader()
            yield writer
        os.replace(tmp_path, filepath)
    except Exception as exc:
        tmp_path.unlink(missing_ok=True)
        raise StorageError(f"Failed to write '{filepath}': {exc}") from exc


class BaseRepository(ABC):
    @property
    @abstractmethod
    def audit_log_path(self) -> Path:
        pass

    @abstractmethod
    def load_books(self) -> dict[str, Book]:
        pass

    @abstractmethod
    def save_books(self, books: Iterable[Book]) -> None:
        pass

    @abstractmethod
    def load_users(self) -> dict[str, BaseUser]:
        pass

    @abstractmethod
    def save_users(self, users: Iterable[BaseUser]) -> None:
        pass

    @abstractmethod
    def load_issues(self) -> list[IssueRecord]:
        pass

    @abstractmethod
    def save_issues(self, issues: Iterable[IssueRecord]) -> None:
        pass

    @abstractmethod
    def export_report(self, books: dict[str, Book], issues: Iterable[IssueRecord], out_path: Path) -> Path:
        pass


class CSVStorage(BaseRepository):
    BOOK_FIELDS = ["book_id", "title", "author", "publisher", "price", "total_qty", "available_qty"]
    USER_FIELDS = ["user_id", "name", "password_hash", "role"]
    ISSUE_FIELDS = ["issue_id", "book_id", "user_id", "issued_date", "due_date", "returned_date", "fine_paid"]

    def __init__(self, data_dir: str | Path = "data") -> None:
        self._data_dir = Path(data_dir)
        self._data_dir.mkdir(parents=True, exist_ok=True)
        self._books_file = self._data_dir / "books.csv"
        self._users_file = self._data_dir / "users.csv"
        self._issues_file = self._data_dir / "issued_books.csv"
        self._audit_file = self._data_dir / "audit.log"

        if not self._users_file.exists():
            default_admin = create_user("ADM001", "System Admin", hash_password("Admin@123"), "admin")
            self.save_users([default_admin])

    @property
    def data_dir(self) -> Path:
        return self._data_dir

    @property
    def audit_log_path(self) -> Path:
        return self._audit_file

    def load_books(self) -> dict[str, Book]:
        books: dict[str, Book] = {}
        for row in stream_csv_rows(self._books_file):
            book = Book(
                book_id=row["book_id"],
                title=row["title"],
                author=row["author"],
                publisher=row["publisher"],
                price=float(row["price"]),
                total_qty=int(row["total_qty"]),
                available_qty=int(row["available_qty"]),
            )
            books[book.book_id] = book
        return books

    def save_books(self, books: Iterable[Book]) -> None:
        with atomic_csv_write(self._books_file, self.BOOK_FIELDS) as writer:
            for b in books:
                writer.writerow(
                    {
                        "book_id": b.book_id,
                        "title": b.title,
                        "author": b.author,
                        "publisher": b.publisher,
                        "price": f"{b.price:.2f}",
                        "total_qty": b.total_qty,
                        "available_qty": b.available_qty,
                    }
                )

    def load_users(self) -> dict[str, BaseUser]:
        users: dict[str, BaseUser] = {}
        for row in stream_csv_rows(self._users_file):
            user = create_user(row["user_id"], row["name"], row["password_hash"], row["role"])
            users[user.user_id] = user
        return users

    def save_users(self, users: Iterable[BaseUser]) -> None:
        with atomic_csv_write(self._users_file, self.USER_FIELDS) as writer:
            for u in users:
                writer.writerow(
                    {
                        "user_id": u.user_id,
                        "name": u.name,
                        "password_hash": u.password_hash,
                        "role": u.get_role(),
                    }
                )

    def load_issues(self) -> list[IssueRecord]:
        records: list[IssueRecord] = []
        for row in stream_csv_rows(self._issues_file):
            records.append(
                IssueRecord(
                    issue_id=row["issue_id"],
                    book_id=row["book_id"],
                    user_id=row["user_id"],
                    issued_date=date.fromisoformat(row["issued_date"]),
                    due_date=date.fromisoformat(row["due_date"]),
                    returned_date=date.fromisoformat(row["returned_date"]) if row["returned_date"] else None,
                    fine_paid=float(row["fine_paid"] or 0.0),
                )
            )
        return records

    def save_issues(self, issues: Iterable[IssueRecord]) -> None:
        with atomic_csv_write(self._issues_file, self.ISSUE_FIELDS) as writer:
            for rec in issues:
                writer.writerow(
                    {
                        "issue_id": rec.issue_id,
                        "book_id": rec.book_id,
                        "user_id": rec.user_id,
                        "issued_date": rec.issued_date.isoformat(),
                        "due_date": rec.due_date.isoformat(),
                        "returned_date": rec.returned_date.isoformat() if rec.returned_date else "",
                        "fine_paid": f"{rec.fine_paid:.1f}",
                    }
                )

    def export_report(self, books: dict[str, Book], issues: Iterable[IssueRecord], out_path: Path) -> Path:
        fields = [
            "record_type",
            "book_id",
            "title",
            "available_qty",
            "total_qty",
            "issue_id",
            "user_id",
            "due_date",
            "overdue_days",
            "estimated_fine",
        ]
        today = date.today()
        with atomic_csv_write(out_path, fields) as writer:
            for b in books.values():
                writer.writerow(
                    {
                        "record_type": "INVENTORY",
                        "book_id": b.book_id,
                        "title": b.title,
                        "available_qty": b.available_qty,
                        "total_qty": b.total_qty,
                        "issue_id": "",
                        "user_id": "",
                        "due_date": "",
                        "overdue_days": 0,
                        "estimated_fine": 0.0,
                    }
                )
            for rec in issues:
                if not rec.is_overdue(today):
                    continue
                book = books.get(rec.book_id)
                writer.writerow(
                    {
                        "record_type": "OVERDUE",
                        "book_id": rec.book_id,
                        "title": book.title if book else rec.book_id,
                        "available_qty": book.available_qty if book else "",
                        "total_qty": book.total_qty if book else "",
                        "issue_id": rec.issue_id,
                        "user_id": rec.user_id,
                        "due_date": rec.due_date.isoformat(),
                        "overdue_days": rec.overdue_days(today),
                        "estimated_fine": f"{rec.calculate_fine(return_date=today):.2f}",
                    }
                )
        return out_path
