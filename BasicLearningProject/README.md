# Library Management System

A simple, beginner-friendly CLI Library Management System in Python. It uses OOP and stores data in CSV files.

## Features

| Role | What you can do |
| :--- | :--- |
| Everyone | Login, view all books, search by title/author, issue a book, return a book, see your issued books |
| Admin only | Add a new book |

### Rules
- A book can be issued only if copies are available.
- Student can hold max **3** books, Admin max **10**.
- The same book cannot be issued twice to the same user.
- A student can return only their own issues; an admin can return any.
- Every change is saved immediately to the CSV files.

## Project Structure

```
main.py                       # entry point, wires everything together
models/
    book.py                   # Book
    user.py                   # User, Student, Admin, create_user()
    issue_record.py           # IssueRecord
storage/csv_storage.py        # CSVStorage (read/write CSV)
services/library_service.py   # LibraryService (business rules)
decorators/logger.py          # @log_action decorator
cli/menu.py                   # LibraryCLI (menus and input)
data/                         # books.csv, users.csv, issued_books.csv
```

## Run

```
python main.py
```

Test logins: `ADM001` / `admin123` (admin), `STU001`..`STU006` / `stu123` (students).

## Class Diagram

```mermaid
classDiagram
    class Book {
        +book_id
        +title
        +author
        +publisher
        +price
        +total_qty
        +available_qty
        +is_available() bool
        +borrow_copy() bool
        +return_copy()
        +to_dict() dict
    }

    class User {
        +user_id
        +name
        +password
        +role
        +get_max_books_allowed()
        +check_password(password) bool
        +to_dict() dict
    }
    class Student {
        +get_max_books_allowed() 3
    }
    class Admin {
        +get_max_books_allowed() 10
    }
    User <|-- Student
    User <|-- Admin

    class IssueRecord {
        +issue_id
        +book_id
        +user_id
        +issued_date
        +to_dict() dict
    }

    class CSVStorage {
        +file_path
        +fieldnames
        +read_all() list
        +write_all(records)
    }

    class LibraryService {
        +books
        +users
        +issues
        +login(user_id, password) User
        +list_books() list
        +search_books(keyword) list
        +get_user_issues(user_id) list
        +issue_book(book_id, user)
        +return_book(issue_id, user)
        +add_book(...)
    }

    class LibraryCLI {
        +service
        +user
        +start()
        +login()
        +show_menu()
    }

    class log_action {
        <<decorator>>
    }

    LibraryCLI --> LibraryService : calls
    LibraryService o-- "3" CSVStorage : books, users, issues
    LibraryService o-- "*" Book : holds
    LibraryService o-- "*" User : holds
    LibraryService o-- "*" IssueRecord : holds
    IssueRecord ..> Book : book_id
    IssueRecord ..> User : user_id
    LibraryService ..> log_action : decorated by
    LibraryService ..> Student : creates via create_user
    LibraryService ..> Admin : creates via create_user
```

## OOP Concepts Used

- **Classes/Objects:** `Book`, `User`, `IssueRecord`
- **Encapsulation:** stock changes only through `borrow_copy()` / `return_copy()`
- **Inheritance and polymorphism:** `Student` and `Admin` override `get_max_books_allowed()`
- **Composition:** `LibraryService` holds storages and model objects; `LibraryCLI` holds the service
- **Decorator:** `@log_action` logs issue, return and add-book calls

## Data Files

- `books.csv`: `book_id,title,author,publisher,price,total_qty,available_qty`
- `users.csv`: `user_id,name,password,role` (plain passwords, for learning only)
- `issued_books.csv`: `issue_id,book_id,user_id,issued_date`
