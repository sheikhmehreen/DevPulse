import unittest
from unittest.mock import patch

from exceptions import (
    DevPulseError,
    DuplicateIDError,
    RecordNotFoundError,
    InvalidOperationError,
)
from utils.decorators import handle_exceptions


class TestCustomExceptions(unittest.TestCase):

    def test_duplicate_id_error(self):
        with self.assertRaises(DuplicateIDError):
            raise DuplicateIDError("Developer already exists.")

    def test_record_not_found_error(self):
        with self.assertRaises(RecordNotFoundError):
            raise RecordNotFoundError("Developer not found.")

    def test_invalid_operation_error(self):
        with self.assertRaises(InvalidOperationError):
            raise InvalidOperationError("Operation not allowed.")

    def test_custom_exceptions_inherit_from_base(self):
        self.assertTrue(issubclass(DuplicateIDError, DevPulseError))
        self.assertTrue(issubclass(RecordNotFoundError, DevPulseError))
        self.assertTrue(issubclass(InvalidOperationError, DevPulseError))


class TestExceptionDecorator(unittest.TestCase):

    def test_decorator_handles_devpulse_exception(self):

        @handle_exceptions
        def sample_function():
            raise DuplicateIDError("Duplicate developer ID.")

        with patch("builtins.print") as mock_print:
            result = sample_function()

        self.assertIsNone(result)
        mock_print.assert_called_once_with(
            "DevPulse Error: Duplicate developer ID."
        )

    def test_decorator_returns_function_result(self):

        @handle_exceptions
        def sample_function():
            return "Success"

        self.assertEqual(sample_function(), "Success")

    def test_decorator_preserves_function_name(self):

        @handle_exceptions
        def sample_function():
            return True

        self.assertEqual(sample_function.__name__, "sample_function")


if __name__ == "__main__":
    unittest.main()