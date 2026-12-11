from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import date
import hmac

from auth_utils import hash_password
from exceptions import BookNotFoundError, OutOfStockError, ValidationError


class BaseUser(ABC):
    def __init__(self, user_id: str, name: str, password_hash: str) -> None:
        if not user_id.strip() or not name.strip() or not password_hash:
            raise ValidationError("User ID, name, and password hash are required.")
        self._user_id = user_id.strip()
        self._name = name.strip()
        self.__password_hash = password_hash

    @property
    def user_id(self) -> str:
        return self._user_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def password_hash(self) -> str:
        return self.__password_hash

    def verify_password(self, plain_password: str) -> bool:
        return hmac.compare_digest(self.__password_hash, hash_password(plain_password))

    @abstractmethod
    def get_role(self) -> str:
        pass

    @abstractmethod
    def get_max_borrow_limit(self) -> int:
        pass

    @abstractmethod
    def can_manage_inventory(self) -> bool:
        pass

    def __str__(self) -> str:
        return f"{self._user_id} | {self._name} ({self.get_role()})"


class Librarian(BaseUser):
    def get_role(self) -> str:
        return "admin"

    def get_max_borrow_limit(self) -> int:
        return 0

    def can_manage_inventory(self) -> bool:
        return True


class Student(BaseUser):
    MAX_BOOKS = 3

    def get_role(self) -> str:
        return "student"

    def get_max_borrow_limit(self) -> int:
        return self.MAX_BOOKS

    def can_manage_inventory(self) -> bool:
        return False


_ROLE_MAP: dict[str, type[BaseUser]] = {
    "admin": Librarian,
    "student": Student,
}


def create_user(user_id: str, name: str, password_hash: str, role: str) -> BaseUser:
    user_cls = _ROLE_MAP.get(role.strip().lower())
    if user_cls is None:
        raise ValidationError(f"Invalid role '{role}'. Expected 'admin' or 'student'.")
    return user_cls(user_id=user_id, name=name, password_hash=password_hash)


class Book:
    def __init__(
        self,
        book_id: str,
        title: str,
        author: str,
        publisher: str,
        price: float,
        total_qty: int,
        available_qty: int | None = None,
    ) -> None:
        if not book_id.strip() or not title.strip() or not author.strip() or not publisher.strip():
            raise ValidationError("Book ID, title, author, and publisher cannot be empty.")

        self._book_id = book_id.strip()
        self.title = title.strip()
        self.author = author.strip()
        self.publisher = publisher.strip()
        self._price = 0.0
        self._total_qty = 0
        self._available_qty = 0

        self.price = price
        self.total_qty = total_qty
        self.available_qty = total_qty if available_qty is None else available_qty

    @property
    def book_id(self) -> str:
        return self._book_id

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        amount = float(value)
        if amount <= 0:
            raise ValidationError("Book price must be greater than 0.")
        self._price = round(amount, 2)

    @property
    def total_qty(self) -> int:
        return self._total_qty

    @total_qty.setter
    def total_qty(self, value: int) -> None:
        qty = int(value)
        if qty < 0 or qty < self.issued_qty:
            raise ValidationError("Total quantity cannot be negative or below issued count.")
        self._total_qty = qty

    @property
    def available_qty(self) -> int:
        return self._available_qty

    @available_qty.setter
    def available_qty(self, value: int) -> None:
        qty = int(value)
        if qty < 0 or qty > self._total_qty:
            raise ValidationError(f"Available quantity must be between 0 and {self._total_qty}.")
        self._available_qty = qty

    @property
    def issued_qty(self) -> int:
        return self._total_qty - self._available_qty

    def update_total_qty(self, new_total_qty: int) -> None:
        new_total = int(new_total_qty)
        if new_total < self.issued_qty:
            raise ValidationError(
                f"Cannot set stock to {new_total}; {self.issued_qty} copies are currently issued."
            )
        issued = self.issued_qty
        self._total_qty = new_total
        self._available_qty = new_total - issued

    def decrement_stock(self) -> None:
        if self._available_qty <= 0:
            raise OutOfStockError(f"Book '{self.title}' is currently out of stock.")
        self._available_qty -= 1

    def increment_stock(self) -> None:
        if self._available_qty >= self._total_qty:
            raise ValidationError(f"Cannot exceed total stock for '{self._book_id}'.")
        self._available_qty += 1

    def __str__(self) -> str:
        return (
            f"[{self._book_id}] {self.title} by {self.author} "
            f"({self.publisher}) | Rs.{self._price:.2f} | "
            f"Avail: {self._available_qty}/{self._total_qty}"
        )


@dataclass
class IssueRecord:
    issue_id: str
    book_id: str
    user_id: str
    issued_date: date
    due_date: date
    returned_date: date | None = None
    fine_paid: float = 0.0

    def is_active(self) -> bool:
        return self.returned_date is None

    def overdue_days(self, on_date: date | None = None) -> int:
        reference_date = self.returned_date or on_date or date.today()
        return max(0, (reference_date - self.due_date).days)

    def is_overdue(self, on_date: date | None = None) -> bool:
        return self.is_active() and self.overdue_days(on_date=on_date) > 0

    def calculate_fine(self, rate_per_day: float = 5.0, return_date: date | None = None) -> float:
        check_date = return_date or date.today()
        days_late = max(0, (check_date - self.due_date).days)
        return round(days_late * rate_per_day, 2)


class LibraryCatalog:
    def __init__(self, books: dict[str, Book] | None = None) -> None:
        self._books: dict[str, Book] = dict(books) if books else {}

    def add(self, book: Book) -> None:
        if book.book_id in self._books:
            raise ValidationError(f"Book '{book.book_id}' already exists.")
        self._books[book.book_id] = book

    def remove(self, book_id: str) -> Book:
        if book_id not in self._books:
            raise BookNotFoundError(f"Book '{book_id}' not found.")
        return self._books.pop(book_id)

    def get(self, book_id: str) -> Book:
        book = self._books.get(book_id)
        if book is None:
            raise BookNotFoundError(f"Book '{book_id}' not found.")
        return book

    def search(self, keyword: str) -> Iterator[Book]:
        term = keyword.strip().lower()
        for book in self._books.values():
            if not term or term in book.book_id.lower() or term in book.title.lower() or term in book.author.lower():
                yield book

    def __len__(self) -> int:
        return len(self._books)

    def __iter__(self) -> Iterator[Book]:
        yield from self._books.values()

    def __contains__(self, book_id: object) -> bool:
        return book_id in self._books
