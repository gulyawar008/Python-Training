import uuid
from collections.abc import Callable, Generator
from datetime import date, datetime, timedelta, timezone

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.api.deps import get_current_user
from app.core.database import Base, get_db
from app.core.security import hash_password, hash_refresh_token
from app.main import app
from app.models.models import BookDB, ImportJobDB, IssueRecordDB, RefreshTokenDB, UserDB

TEST_DATABASE_URL = "sqlite:///:memory:"


def _attach_utc_tz(target: RefreshTokenDB, *_args) -> None:
    """SQLite drops tzinfo on DateTime(timezone=True); restore UTC on read."""
    if target.expires_at is not None and target.expires_at.tzinfo is None:
        target.expires_at = target.expires_at.replace(tzinfo=timezone.utc)


event.listen(RefreshTokenDB, "load", _attach_utc_tz)
event.listen(RefreshTokenDB, "refresh", _attach_utc_tz)


@pytest.fixture()
def db_session() -> Generator[Session, None, None]:
    """Provide a fresh, isolated in-memory database session per test."""
    engine = create_engine(
        TEST_DATABASE_URL,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)
        engine.dispose()


@pytest.fixture()
def admin_user(db_session: Session) -> UserDB:
    """Create a throwaway admin user for tests (never uses real credentials)."""
    user = UserDB(
        user_id="TEST_ADM",
        name="Test Admin",
        email="test-admin@example.com",
        password_hash="not-used-in-dep-override",
        role="admin",
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


@pytest.fixture()
def student_user(db_session: Session) -> UserDB:
    """Create a throwaway student user for tests (never uses real credentials)."""
    user = UserDB(
        user_id="TEST_STU",
        name="Test Student",
        email="test-student@example.com",
        password_hash="not-used-in-dep-override",
        role="student",
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


@pytest.fixture()
def client(db_session: Session) -> Generator[TestClient, None, None]:
    """TestClient wired to the isolated test DB with clean override teardown."""

    def _override_get_db() -> Generator[Session, None, None]:
        yield db_session

    app.dependency_overrides[get_db] = _override_get_db
    try:
        yield TestClient(app)
    finally:
        app.dependency_overrides.clear()


@pytest.fixture()
def admin_client(client: TestClient, admin_user: UserDB) -> TestClient:
    """TestClient authenticated as an admin user."""
    app.dependency_overrides[get_current_user] = lambda: admin_user
    return client


@pytest.fixture()
def student_client(client: TestClient, student_user: UserDB) -> TestClient:
    """TestClient authenticated as a student user."""
    app.dependency_overrides[get_current_user] = lambda: student_user
    return client


@pytest.fixture()
def make_book(db_session: Session) -> Callable[..., BookDB]:
    """Factory fixture to insert book records with sensible defaults."""

    def _make_book(
        *,
        book_id: str | None = None,
        title: str = "Clean Code",
        author: str = "Robert C. Martin",
        publisher: str = "Prentice Hall",
        price: float = 45.50,
        total_qty: int = 5,
        available_qty: int | None = None,
    ) -> BookDB:
        book = BookDB(
            book_id=book_id or str(uuid.uuid4()),
            title=title,
            author=author,
            publisher=publisher,
            price=price,
            total_qty=total_qty,
            available_qty=total_qty if available_qty is None else available_qty,
        )
        db_session.add(book)
        db_session.commit()
        db_session.refresh(book)
        return book

    return _make_book


@pytest.fixture()
def make_user(db_session: Session) -> Callable[..., UserDB]:
    """Factory fixture to insert user records with a real password hash."""

    def _make_user(
        *,
        user_id: str | None = None,
        name: str = "Test User",
        email: str | None = None,
        password: str = "test-password",
        role: str = "student",
    ) -> UserDB:
        uid = user_id or f"U{uuid.uuid4().hex[:8].upper()}"
        user = UserDB(
            user_id=uid,
            name=name,
            email=email or f"{uid.lower()}@example.com",
            password_hash=hash_password(password),
            role=role,
        )
        db_session.add(user)
        db_session.commit()
        db_session.refresh(user)
        return user

    return _make_user


@pytest.fixture()
def make_issue(db_session: Session) -> Callable[..., IssueRecordDB]:
    """Factory fixture to insert issue records."""

    def _make_issue(
        *,
        book: BookDB,
        user: UserDB,
        issue_id: str | None = None,
        issued_date: date | None = None,
    ) -> IssueRecordDB:
        record = IssueRecordDB(
            issue_id=issue_id or str(uuid.uuid4()),
            book_id=book.book_id,
            user_id=user.user_id,
            issued_date=issued_date or date.today(),
        )
        db_session.add(record)
        db_session.commit()
        db_session.refresh(record)
        return record

    return _make_issue


@pytest.fixture()
def make_import_job(db_session: Session) -> Callable[..., ImportJobDB]:
    """Factory fixture to insert CSV import job records."""

    def _make_import_job(
        *,
        user_id: str,
        job_id: str | None = None,
        filename: str = "books.csv",
        file_path: str = "uploads/books.csv",
        status: str = "pending",
        created_count: int = 0,
        error_count: int = 0,
        errors_json: str | None = "[]",
        message: str | None = "Import accepted",
        created_at: datetime | None = None,
    ) -> ImportJobDB:
        job = ImportJobDB(
            job_id=job_id or str(uuid.uuid4()),
            user_id=user_id,
            filename=filename,
            file_path=file_path,
            status=status,
            created_count=created_count,
            error_count=error_count,
            errors_json=errors_json,
            message=message,
            created_at=created_at or datetime.now(timezone.utc),
        )
        db_session.add(job)
        db_session.commit()
        db_session.refresh(job)
        return job

    return _make_import_job


@pytest.fixture()
def make_refresh_token(db_session: Session) -> Callable[..., tuple[RefreshTokenDB, str]]:
    """Factory fixture to insert refresh token / session rows; returns (row, raw_token)."""

    def _make_refresh_token(
        *,
        user: UserDB,
        token_id: str | None = None,
        raw_token: str | None = None,
        expires_at: datetime | None = None,
        revoked: bool = False,
    ) -> tuple[RefreshTokenDB, str]:
        raw = raw_token or f"rt-{uuid.uuid4().hex}"
        row = RefreshTokenDB(
            token_id=token_id or str(uuid.uuid4()),
            user_id=user.user_id,
            token_hash=hash_refresh_token(raw),
            expires_at=expires_at or (datetime.now(timezone.utc) + timedelta(days=7)),
            revoked=revoked,
        )
        db_session.add(row)
        db_session.commit()
        db_session.refresh(row)
        return row, raw

    return _make_refresh_token
