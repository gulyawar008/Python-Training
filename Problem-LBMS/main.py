from __future__ import annotations

from collections.abc import Iterator
from datetime import date
import getpass
from pathlib import Path
import sys

from exceptions import LibraryError, ValidationError
from models import BaseUser, Book
from service import LibraryService
from storage import CSVStorage


class LibraryCLI:
    def __init__(self, service: LibraryService) -> None:
        self._service = service

    def run(self) -> None:
        print("===== Library Management System =====")
        while True:
            print("\n1. Librarian Login\n2. Student Login\n3. Exit")
            choice = input("Select option: ").strip()

            if choice == "1":
                self._login_and_open_menu("admin")
            elif choice == "2":
                self._login_and_open_menu("student")
            elif choice == "3":
                print("Goodbye!")
                break
            else:
                print("Invalid menu option.")

    def _login_and_open_menu(self, expected_role: str) -> None:
        user_id = input("User ID: ").strip()
        password = self._prompt_password("Password (hidden): ")

        try:
            user = self._service.authenticate(user_id, password)
        except LibraryError as exc:
            print(f"[Auth Failed] {exc}")
            return

        if user.get_role() != expected_role:
            print(f"[Access Denied] '{user.user_id}' is not a {expected_role} account.")
            return

        print(f"\nWelcome, {user.name}!")
        if user.can_manage_inventory():
            self._librarian_menu(user)
        else:
            self._student_menu(user)

    def _librarian_menu(self, librarian: BaseUser) -> None:
        while True:
            print(
                "\n--- Librarian Menu ---\n"
                "1. Add Book\n2. Update Stock\n3. Delete Book\n"
                "4. View All Books\n5. Search Books\n6. View Issued & Overdue\n"
                "7. Add User\n8. Delete User\n9. Export Overdue Report\n10. Logout"
            )
            option = input("Select option: ").strip()
            try:
                if option == "1":
                    book = self._service.add_book(
                        librarian,
                        input("Title: "),
                        input("Author: "),
                        input("Publisher: "),
                        self._prompt_float("Price: "),
                        self._prompt_int("Quantity: "),
                    )
                    print(f"Added: {book}")
                elif option == "2":
                    book = self._service.update_book_stock(
                        librarian, input("Book ID: "), self._prompt_int("New Total Quantity: ")
                    )
                    print(f"Updated: {book}")
                elif option == "3":
                    deleted = self._service.delete_book(librarian, input("Book ID to delete: "))
                    print(f"Deleted book '{deleted}'.")
                elif option == "4":
                    self._print_books(self._service.list_all_books())
                elif option == "5":
                    self._print_books(self._service.search_books(input("Keyword: ")))
                elif option == "6":
                    self._print_active_issues()
                elif option == "7":
                    user = self._service.add_user(
                        librarian,
                        input("User ID: "),
                        input("Name: "),
                        self._prompt_password("Password (hidden): "),
                        input("Role (admin/student): "),
                    )
                    print(f"Created user: {user}")
                elif option == "8":
                    deleted_uid = self._service.delete_user(librarian, input("User ID to delete: "))
                    print(f"Deleted user '{deleted_uid}'.")
                elif option == "9":
                    saved = self._service.export_overdue_report(librarian)
                    print(f"Report exported to: {saved}")
                elif option == "10":
                    print("Logging out...")
                    break
                else:
                    print("Invalid option.")
            except LibraryError as exc:
                print(f"[Error] {exc}")

    def _student_menu(self, student: BaseUser) -> None:
        while True:
            print(
                "\n--- Student Menu ---\n"
                "1. View All Books\n2. Search Books\n3. Borrow Book\n"
                "4. Return Book\n5. My Borrowed Books\n6. Logout"
            )
            option = input("Select option: ").strip()
            try:
                if option == "1":
                    self._print_books(self._service.list_all_books())
                elif option == "2":
                    self._print_books(self._service.search_books(input("Keyword: ")))
                elif option == "3":
                    rec = self._service.borrow_book(student, input("Book ID to borrow: "))
                    print(f"Borrowed '{rec.book_id}' (ID: {rec.issue_id}). Due: {rec.due_date}")
                elif option == "4":
                    rec = self._service.return_book(student, input("Book ID to return: "))
                    print(f"Returned '{rec.book_id}'. Fine paid: Rs.{rec.fine_paid:.2f}")
                elif option == "5":
                    self._print_active_issues(user_id=student.user_id)
                elif option == "6":
                    print("Logging out...")
                    break
                else:
                    print("Invalid option.")
            except LibraryError as exc:
                print(f"[Error] {exc}")

    def _print_books(self, books: Iterator[Book]) -> None:
        found = False
        for book in books:
            print(f"  {book}")
            found = True
        if not found:
            print("No matching books found.")

    def _print_active_issues(self, user_id: str | None = None) -> None:
        records = list(self._service.iter_active_issues(user_id=user_id))
        if not records:
            print("No active borrowed books.")
            return
        today = date.today()
        for rec in records:
            extra = (
                f" | OVERDUE ({rec.overdue_days(today)}d, Fine: Rs.{rec.calculate_fine(self._service.fine_per_day, today):.2f})"
                if rec.is_overdue(today)
                else " | ON TIME"
            )
            print(f"  {rec.issue_id} | {rec.book_id} | User: {rec.user_id} | Due: {rec.due_date}{extra}")

    @staticmethod
    def _prompt_password(prompt: str) -> str:
        if not sys.stdin.isatty():
            return input(prompt)
        try:
            return getpass.getpass(prompt)
        except Exception:
            return input(prompt)

    @staticmethod
    def _prompt_int(prompt: str) -> int:
        try:
            return int(input(prompt).strip())
        except ValueError as exc:
            raise ValidationError("Please enter a valid whole number.") from exc

    @staticmethod
    def _prompt_float(prompt: str) -> float:
        try:
            return float(input(prompt).strip())
        except ValueError as exc:
            raise ValidationError("Please enter a valid numeric amount.") from exc


def main() -> None:
    data_dir = Path(__file__).resolve().parent / "data"
    cli = LibraryCLI(LibraryService(CSVStorage(data_dir)))
    try:
        cli.run()
    except (KeyboardInterrupt, EOFError):
        print("\nSession interrupted. Goodbye!")


if __name__ == "__main__":
    main()
