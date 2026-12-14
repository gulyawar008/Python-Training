class LibraryCLI:
    def __init__(self, service):
        self.service = service
        self.user = None

    def start(self):
        print("=== Library Management System ===")
        if not self.login():
            return
        while True:
            self.show_menu()
            choice = input("Choose: ").strip()
            if choice == "1":
                self.show_books(self.service.list_books())
            elif choice == "2":
                self.search()
            elif choice == "3":
                self.issue()
            elif choice == "4":
                self.return_book()
            elif choice == "5":
                self.my_books()
            elif choice == "6" and self.user.role == "admin":
                self.add_book()
            elif choice == "0":
                print("Bye!")
                break
            else:
                print("Invalid choice.")

    def login(self):
        for _ in range(3):
            user_id = input("User ID: ").strip()
            password = input("Password: ").strip()
            self.user = self.service.login(user_id, password)
            if self.user:
                print(f"Welcome, {self.user.name} ({self.user.role})")
                return True
            print("Wrong ID or password.")
        print("Too many attempts.")
        return False

    def show_menu(self):
        print("\n1. View all books")
        print("2. Search books")
        print("3. Issue a book")
        print("4. Return a book")
        print("5. My issued books")
        if self.user.role == "admin":
            print("6. Add new book")
        print("0. Exit")

    def show_books(self, books):
        if not books:
            print("No books found.")
            return
        for book in books:
            print(book)

    def search(self):
        keyword = input("Search title/author: ")
        self.show_books(self.service.search_books(keyword))

    def issue(self):
        book_id = input("Book ID: ").strip()
        ok, message = self.service.issue_book(book_id, self.user)
        print(message)

    def return_book(self):
        issue_id = input("Issue ID (e.g. ISS001): ").strip()
        ok, message = self.service.return_book(issue_id, self.user)
        print(message)

    def my_books(self):
        issues = self.service.get_user_issues(self.user.user_id)
        if not issues:
            print("You have no books issued.")
        for issue in issues:
            print(issue.issue_id, issue.book_id, issue.issued_date)

    def add_book(self):
        book_id = input("Book ID: ").strip()
        title = input("Title: ").strip()
        author = input("Author: ").strip()
        publisher = input("Publisher: ").strip()
        price = input("Price: ").strip()
        qty = input("Quantity: ").strip()
        ok, message = self.service.add_book(book_id, title, author, publisher, price, qty)
        print(message)
