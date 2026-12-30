from datetime import datetime, timedelta, timezone

import jwt
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.security import create_access_token
from app.models.models import UserDB


def _bearer(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def test_real_jwt_allows_authenticated_access(
    client: TestClient,
    make_user,
    make_refresh_token,
):
    user = make_user(user_id="JWT_ADM", email="jwt-admin@example.com", role="admin")
    session_row, _ = make_refresh_token(user=user)
    token = create_access_token(user.user_id, user.role, session_row.token_id)

    response = client.get("/books/", headers=_bearer(token))

    assert response.status_code == 200


def test_real_jwt_expired_returns_401(client: TestClient):
    expired_token = jwt.encode(
        {
            "sub": "JWT_USR",
            "role": "student",
            "sid": "any-session",
            "exp": datetime.now(timezone.utc) - timedelta(minutes=1),
        },
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM,
    )

    response = client.get("/books/", headers=_bearer(expired_token))

    assert response.status_code == 401
    assert response.json()["detail"] == "Token expired"
    assert response.headers["www-authenticate"] == "Bearer"


def test_real_jwt_invalid_signature_returns_401(client: TestClient):
    bad_token = jwt.encode(
        {
            "sub": "JWT_USR",
            "role": "student",
            "sid": "any-session",
            "exp": datetime.now(timezone.utc) + timedelta(minutes=5),
        },
        "wrong-secret-key-that-is-definitely-long-enough-123456",
        algorithm=settings.JWT_ALGORITHM,
    )

    response = client.get("/books/", headers=_bearer(bad_token))

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid token"


def test_real_jwt_revoked_session_returns_401(
    client: TestClient,
    make_user,
    make_refresh_token,
):
    user = make_user(user_id="JWT_REV", email="jwt-rev@example.com", role="student")
    session_row, _ = make_refresh_token(user=user, revoked=True)
    token = create_access_token(user.user_id, user.role, session_row.token_id)

    response = client.get("/books/", headers=_bearer(token))

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid token"


def test_real_jwt_expired_session_returns_401(
    client: TestClient,
    make_user,
    make_refresh_token,
):
    user = make_user(user_id="JWT_EXP", email="jwt-exp@example.com", role="student")
    session_row, _ = make_refresh_token(
        user=user,
        expires_at=datetime.now(timezone.utc) - timedelta(minutes=1),
    )
    token = create_access_token(user.user_id, user.role, session_row.token_id)

    response = client.get("/books/", headers=_bearer(token))

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid token"


def test_real_jwt_mismatched_user_or_deleted_user_returns_401(
    client: TestClient,
    db_session: Session,
    make_user,
    make_refresh_token,
):
    user = make_user(user_id="JWT_DEL", email="jwt-del@example.com", role="student")
    session_row, _ = make_refresh_token(user=user)

    wrong_sub = create_access_token("SOMEONE_ELSE", user.role, session_row.token_id)
    assert client.get("/books/", headers=_bearer(wrong_sub)).status_code == 401

    valid_token = create_access_token(user.user_id, user.role, session_row.token_id)
    db_session.delete(db_session.get(UserDB, user.user_id))
    db_session.commit()

    response = client.get("/books/", headers=_bearer(valid_token))
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid token"


def test_real_jwt_student_denied_on_admin_route(
    client: TestClient,
    make_user,
    make_refresh_token,
):
    student = make_user(user_id="JWT_STU", email="jwt-stu@example.com", role="student")
    session_row, _ = make_refresh_token(user=student)
    token = create_access_token(student.user_id, student.role, session_row.token_id)

    response = client.get("/imports/", headers=_bearer(token))

    assert response.status_code == 403
    assert response.json()["detail"] == "Admin only"
