from datetime import datetime, timedelta, timezone

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.core.security import hash_refresh_token
from app.models.models import RefreshTokenDB, UserDB


def test_login_success_case_insensitive_and_stores_hashed_refresh_token(
    client: TestClient,
    db_session: Session,
    make_user,
):
    make_user(
        user_id="USR100",
        email="usr100@example.com",
        password="strong-password",
        role="student",
    )

    response = client.post("/login", json={"user_id": "usr100", "password": "strong-password"})

    assert response.status_code == 200
    data = response.json()
    assert data["token_type"] == "bearer"
    assert data["access_token"]
    assert data["refresh_token"]

    stored = (
        db_session.query(RefreshTokenDB)
        .filter_by(token_hash=hash_refresh_token(data["refresh_token"]))
        .first()
    )
    assert stored is not None
    assert stored.user_id == "USR100"
    assert stored.revoked is False


def test_login_invalid_credentials(client: TestClient, make_user):
    make_user(user_id="USR101", email="usr101@example.com", password="correct")

    wrong_pw = client.post("/login", json={"user_id": "USR101", "password": "wrong"})
    assert wrong_pw.status_code == 401
    assert wrong_pw.json()["detail"] == "Invalid user ID or password"

    unknown_user = client.post("/login", json={"user_id": "NOPE", "password": "correct"})
    assert unknown_user.status_code == 401
    assert unknown_user.json()["detail"] == "Invalid user ID or password"


def test_refresh_rotates_token_and_revokes_previous(
    client: TestClient,
    db_session: Session,
    make_user,
):
    make_user(user_id="USR102", email="usr102@example.com", password="pw")
    login_resp = client.post("/login", json={"user_id": "USR102", "password": "pw"})
    old_refresh = login_resp.json()["refresh_token"]

    refresh_resp = client.post("/refresh", json={"refresh_token": old_refresh})

    assert refresh_resp.status_code == 200
    new_data = refresh_resp.json()
    assert new_data["refresh_token"] != old_refresh
    assert new_data["token_type"] == "bearer"

    old_row = (
        db_session.query(RefreshTokenDB)
        .filter_by(token_hash=hash_refresh_token(old_refresh))
        .first()
    )
    assert old_row is not None
    assert old_row.revoked is True

    reuse_resp = client.post("/refresh", json={"refresh_token": old_refresh})
    assert reuse_resp.status_code == 401
    assert reuse_resp.json()["detail"] == "Invalid refresh token"


def test_refresh_rejects_unknown_and_expired_token(
    client: TestClient,
    make_user,
    make_refresh_token,
):
    unknown = client.post("/refresh", json={"refresh_token": "does-not-exist"})
    assert unknown.status_code == 401
    assert unknown.json()["detail"] == "Invalid refresh token"

    user = make_user(user_id="USR103", email="usr103@example.com")
    _, expired_raw = make_refresh_token(
        user=user,
        expires_at=datetime.now(timezone.utc) - timedelta(minutes=5),
    )
    expired = client.post("/refresh", json={"refresh_token": expired_raw})
    assert expired.status_code == 401
    assert expired.json()["detail"] == "Invalid refresh token"


def test_refresh_rejects_when_user_deleted(
    client: TestClient,
    db_session: Session,
    make_user,
    make_refresh_token,
):
    user = make_user(user_id="USR104", email="usr104@example.com")
    _, raw_token = make_refresh_token(user=user)
    db_session.delete(db_session.get(UserDB, user.user_id))
    db_session.commit()

    response = client.post("/refresh", json={"refresh_token": raw_token})
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid refresh token"


def test_logout_revokes_refresh_token(
    client: TestClient,
    db_session: Session,
    make_user,
    make_refresh_token,
):
    user = make_user(user_id="USR105", email="usr105@example.com")
    row, raw_token = make_refresh_token(user=user)

    response = client.post("/logout", json={"refresh_token": raw_token})

    assert response.status_code == 200
    assert response.json() == {"message": "Logged out"}
    db_session.refresh(row)
    assert row.revoked is True


def test_logout_unknown_token_returns_401(client: TestClient):
    response = client.post("/logout", json={"refresh_token": "missing-token"})

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid refresh token"
