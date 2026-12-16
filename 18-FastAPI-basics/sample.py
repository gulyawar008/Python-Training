"""One-time import of data/*.csv into PostgreSQL. Run from project root:
python -m backend.seed_from_csv
"""
import csv
from datetime import date

from backend.db_models import BookDB, IssueRecordDB, UserDB
from utils.db import Base, SessionLocal, engine
from utils.security import hash_password


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(BookDB).first() or db.query(UserDB).first():
            print("Tables already contain data; nothing imported.")
            return

        for r in read_csv("data/books.csv"):
            db.add(BookDB(
                book_id=r["book_id"], title=r["title"], author=r["author"],
                publisher=r["publisher"], price=r["price"],
                total_qty=int(r["total_qty"]), available_qty=int(r["available_qty"]),
            ))
        for r in read_csv("data/users.csv"):
            db.add(UserDB(
                user_id=r["user_id"], name=r["name"],
                password_hash=hash_password(r["password"]), role=r["role"],
            ))
        db.flush()
        for r in read_csv("data/issued_books.csv"):
            db.add(IssueRecordDB(
                issue_id=r["issue_id"], book_id=r["book_id"], user_id=r["user_id"],
                issued_date=date.fromisoformat(r["issued_date"]),
            ))
        db.commit()
        print("Imported books, users and issue records.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
