import functools
from datetime import datetime


def log_action(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        time_now = datetime.now().strftime("%H:%M:%S")
        print(f"[LOG {time_now}] {func.__name__} called")
        return func(*args, **kwargs)

    return wrapper
