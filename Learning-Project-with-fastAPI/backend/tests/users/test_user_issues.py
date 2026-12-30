from datetime import date

from fastapi.testclient import TestClient


def test_user_can_view_own_issues_case_insensitive(
    student_client: TestClient,
    student_user,
    make_book,
    make_issue,
):
    b1 = make_book(title="Book One")
    b2 = make_book(title="Book Two")
    older = make_issue(book=b1, user=student_user, issued_date=date(2026, 1, 10))
    newer = make_issue(book=b2, user=student_user, issued_date=date(2026, 1, 20))

    response = student_client.get(f"/users/{student_user.user_id.lower()}/issues")

    assert response.status_code == 200
    items = response.json()
    assert [item["issue_id"] for item in items] == [older.issue_id, newer.issue_id]


def test_student_cannot_view_other_users_issues(student_client: TestClient, make_user):
    other = make_user(user_id="OTHER_STU", email="other@example.com", role="student")

    response = student_client.get(f"/users/{other.user_id}/issues")

    assert response.status_code == 403
    assert response.json()["detail"] == "You can only view your own issues"


def test_admin_can_view_any_users_issues(
    admin_client: TestClient,
    student_user,
    make_book,
    make_issue,
):
    book = make_book(title="Borrowed Book")
    issue = make_issue(book=book, user=student_user)

    response = admin_client.get(f"/users/{student_user.user_id}/issues")

    assert response.status_code == 200
    items = response.json()
    assert len(items) == 1
    assert items[0]["issue_id"] == issue.issue_id


def test_user_issues_unauthorized(client: TestClient, student_user):
    response = client.get(f"/users/{student_user.user_id}/issues")

    assert response.status_code in (401, 403)
