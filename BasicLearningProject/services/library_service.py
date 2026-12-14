from datetime import date

from decorators.logger import log_action
from models.book import Book
from models.issue_record import IssueRecord
from models.user import create_user


class LibraryService:
    def __init__(self, book_storage, user_storage, issue_storage):
        self.book_storage = book_storage
        self.user_storage = user_storage
        self.issue_storage = issue_storage

        # load everything from csv into objects once
        self.books = [Book(**row) for row in book_storage.read_all()]
        self.users = [create_user(**row) for row in user_storage.read_all()]
        self.issues = [IssueRecord(**row) for row in issue_storage.read_all()]

    # ---------- helpers ----------
    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id.upper():
                return book
        return None

    def find_user(self, user_id):
        for user in self.users:
            if user.user_id == user_id.upper():
                return user
        return None

    def count_user_issues(self, user_id):
        count = 0
        for issue in self.issues:
            if issue.user_id == user_id:
                count += 1
        return count

    def save_books(self):
        self.book_storage.write_all([b.to_dict() for b in self.books])

    def save_issues(self):
        self.issue_storage.write_all([i.to_dict() for i in self.issues])

    def next_issue_id(self):
        biggest = 0
        for issue in self.issues:
            number = int(issue.issue_id.replace("ISS", ""))
            if number > biggest:
                biggest = number
        return f"ISS{biggest + 1:03d}"

    # ---------- main features ----------
    def login(self, user_id, password):
        user = self.find_user(user_id)
        if user and user.check_password(password):
            return user
        return None

    def list_books(self):
        return self.books

    def search_books(self, keyword):
        keyword = keyword.lower()
        return [b for b in self.books
                if keyword in b.title.lower() or keyword in b.author.lower()]

    def get_user_issues(self, user_id):
        return [i for i in self.issues if i.user_id == user_id]

    @log_action
    def issue_book(self, book_id, user):
        book = self.find_book(book_id)
        if book is None:
            return False, "Book not found."
        if not book.is_available():
            return False, "No copies available right now."
        if self.count_user_issues(user.user_id) >= user.get_max_books_allowed():
            return False, f"Limit reached ({user.get_max_books_allowed()} books)."
        for issue in self.issues:
            if issue.user_id == user.user_id and issue.book_id == book.book_id:
                return False, "You already have this book."

        book.borrow_copy()
        self.issues.append(
            IssueRecord(self.next_issue_id(), book.book_id, user.user_id, str(date.today()))
        )
        self.save_books()
        self.save_issues()
        return True, f"'{book.title}' issued."

    @log_action
    def return_book(self, issue_id, user):
        for issue in self.issues:
            if issue.issue_id == issue_id.upper():
                if issue.user_id != user.user_id and user.role != "admin":
                    return False, "This is not your issue record."
                self.issues.remove(issue)
                self.find_book(issue.book_id).return_copy()
                self.save_books()
                self.save_issues()
                return True, "Book returned."
        return False, "Issue ID not found."

    @log_action
    def add_book(self, book_id, title, author, publisher, price, qty):
        if self.find_book(book_id):
            return False, "Book ID already exists."
        try:
            book = Book(book_id.upper(), title, author, publisher, price, qty, qty)
        except ValueError:
            return False, "Price and quantity must be numbers."
        self.books.append(book)
        self.save_books()
        return True, "Book added."
