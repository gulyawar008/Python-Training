from sqlalchemy import Boolean, Column, Date, DateTime, ForeignKey, Integer, Numeric, String, UniqueConstraint

from app.core.database import Base


class BookDB(Base):
    __tablename__ = "books"

    book_id = Column(String(36), primary_key=True)
    title = Column(String(200), nullable=False)
    author = Column(String(200), nullable=False)
    publisher = Column(String(200), nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    total_qty = Column(Integer, nullable=False)
    available_qty = Column(Integer, nullable=False)


class UserDB(Base):
    __tablename__ = "users"

    user_id = Column(String(20), primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    password_hash = Column(String(300), nullable=False)
    role = Column(String(20), nullable=False)  # "admin" or "student"


class IssueRecordDB(Base):
    __tablename__ = "issue_records"
    __table_args__ = (UniqueConstraint("book_id", "user_id", name="uq_issue_book_user"),)

    issue_id = Column(String(36), primary_key=True)
    book_id = Column(String(36), ForeignKey("books.book_id"), nullable=False)
    user_id = Column(String(20), ForeignKey("users.user_id"), nullable=False)
    issued_date = Column(Date, nullable=False)


class RefreshTokenDB(Base):
    __tablename__ = "refresh_tokens"

    token_id = Column(String(36), primary_key=True)
    user_id = Column(String(20), ForeignKey("users.user_id"), nullable=False)
    token_hash = Column(String(64), nullable=False, unique=True)
    expires_at = Column(DateTime(timezone=True), nullable=False)
    revoked = Column(Boolean, nullable=False, default=False)


class ImportJobDB(Base):
    __tablename__ = "import_jobs"

    job_id = Column(String(36), primary_key=True)
    user_id = Column(String(20), ForeignKey("users.user_id"), nullable=False)
    filename = Column(String(200), nullable=False)
    file_path = Column(String(400), nullable=False)
    status = Column(String(20), nullable=False)  # pending | running | completed | failed
    created_count = Column(Integer, nullable=False, default=0)
    error_count = Column(Integer, nullable=False, default=0)
    errors_json = Column(String, nullable=True)  # first few row errors, stored as JSON text
    message = Column(String(400), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False)
