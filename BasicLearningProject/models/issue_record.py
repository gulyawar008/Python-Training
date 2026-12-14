class IssueRecord:
    def __init__(self, issue_id, book_id, user_id, issued_date):
        self.issue_id = issue_id
        self.book_id = book_id
        self.user_id = user_id
        self.issued_date = issued_date

    def to_dict(self):
        return {
            "issue_id": self.issue_id,
            "book_id": self.book_id,
            "user_id": self.user_id,
            "issued_date": self.issued_date,
        }
