from functools import wraps
from exceptions import DevPulseError


def handle_exceptions(func):
    """Handle expected DevPulse application exceptions."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except DevPulseError as error:
            print(f"DevPulse Error: {error}")
            return None

    return wrapper