class DevPulseError(Exception):
    """Base exception for DevPulse."""


class DuplicateIDError(DevPulseError):
    """Raised when an ID already exists."""


class RecordNotFoundError(DevPulseError):
    """Raised when a requested record does not exist."""


class InvalidOperationError(DevPulseError):
    """Raised when an operation cannot be performed."""