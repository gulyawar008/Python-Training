from __future__ import annotations

from datetime import datetime
from functools import wraps
from pathlib import Path

from exceptions import UnauthorizedError


def require_role(*allowed_roles: str):
    allowed = {role.lower() for role in allowed_roles}

    def decorator(func):
        @wraps(func)
        def wrapper(self, actor, *args, **kwargs):
            if actor is None or not hasattr(actor, "get_role"):
                raise UnauthorizedError("Authenticated user is required.")
            role = actor.get_role().lower()
            if role not in allowed:
                raise UnauthorizedError(f"Access denied for role '{role}' on '{func.__name__}'.")
            return func(self, actor, *args, **kwargs)

        return wrapper

    return decorator


def audit_log(action_name: str | None = None):
    def decorator(func):
        @wraps(func)
        def wrapper(self, actor, *args, **kwargs):
            user_id = getattr(actor, "user_id", "SYSTEM")
            log_path = getattr(getattr(self, "_repo", None), "audit_log_path", Path("data/audit.log"))
            action = action_name or func.__name__

            try:
                result = func(self, actor, *args, **kwargs)
                _write_log(log_path, user_id, action, "SUCCESS", _result_summary(result))
                return result
            except Exception as exc:
                _write_log(log_path, user_id, action, "FAILED", f"{exc.__class__.__name__}: {exc}")
                raise

        return wrapper

    return decorator


def _write_log(log_path: Path, user_id: str, action: str, status: str, details: str) -> None:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with log_path.open("a", encoding="utf-8") as log_file:
        log_file.write(f"{timestamp} | user={user_id} | action={action} | status={status} | details={details}\n")


def _result_summary(result) -> str:
    if hasattr(result, "issue_id") and hasattr(result, "book_id"):
        return f"book_id={result.book_id} issue_id={result.issue_id} fine={result.fine_paid}"
    if hasattr(result, "book_id"):
        return f"book_id={result.book_id}"
    if hasattr(result, "user_id"):
        return f"target_user={result.user_id}"
    if isinstance(result, Path):
        return f"report_path={result}"
    return str(result) if result else "completed"
