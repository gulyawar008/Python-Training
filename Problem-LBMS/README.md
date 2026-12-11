Objective:
Design and build a modular, CLI-based Library Management System in Python using CSV files for persistent data storage. The system should follow a clean, layered architecture by separating domain models, storage/file handling, business logic, and CLI presentation to ensure maintainability, readability, and scalability. It should support efficient library operations along with optional CSV/Excel report generation.


### Functional Requirements

- Role-Based Authentication:
Support two roles (Librarian and Student) loaded from data/users.csv.
Passwords must be validated for strength (is_strong_password) and stored as SHA-256 hashes (never plain text).

- Librarian Operations:
Add books (with price and stock validation), update stock, and delete books (blocked if any copy is currently issued).
Add/delete users and view full inventory or currently issued/overdue books.

- Export an Overdue & Inventory Report to CSV (or .xlsx via openpyxl).
Student Operations:
Browse/search books lazily (paginated output—e.g., 5 books at a time) by title or author.

- Borrow a book (enforcing max borrow limit of 3 books and available stock > 0, assigning a 14-day due date).
Return a book (calculating late fines if returned after the due date).
Audit Trail & Safety:
- Every sensitive action (add_book, delete_book, borrow_book, return_book, add_user) must be automatically logged to data/audit.log with timestamp, user ID, and status.
- File writes must never leave CSV files half-written/corrupted if an error occurs mid-write.