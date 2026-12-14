class Book:
    def __init__(self, book_id, title, author, publisher, price, total_qty, available_qty):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.publisher = publisher
        self.price = float(price)
        self.total_qty = int(total_qty)
        self.available_qty = int(available_qty)

    def is_available(self):
        return self.available_qty > 0

    def borrow_copy(self):
        if not self.is_available():
            return False
        self.available_qty -= 1
        return True

    def return_copy(self):
        if self.available_qty < self.total_qty:
            self.available_qty += 1

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "publisher": self.publisher,
            "price": f"{self.price:.2f}",
            "total_qty": self.total_qty,
            "available_qty": self.available_qty,
        }

    def __str__(self):
        return f"{self.book_id:<30} {self.title[:35]:<35} {self.author[:25]:<25} {self.available_qty}/{self.total_qty}"
