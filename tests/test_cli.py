
import unittest
from unittest.mock import patch
from io import StringIO
from datetime import date

import main
from services.workspace import Workspace


class TestCLI(unittest.TestCase):

    def setUp(self):
        self.original_workspace = main.workspace
        main.workspace = Workspace()

    def tearDown(self):
        main.workspace = self.original_workspace

    def test_display_menu(self):
        with patch("sys.stdout", new_callable=StringIO) as output:
            main.display_menu()

        self.assertIn("DEVPULSE", output.getvalue())
        self.assertIn("Register Developer", output.getvalue())
        self.assertIn("Exit", output.getvalue())

    def test_exit_application(self):
        with patch("builtins.input", return_value="0"):
            with patch("sys.stdout", new_callable=StringIO) as output:
                main.main()

        self.assertIn("Exiting DevPulse", output.getvalue())

    def test_invalid_menu_choice(self):
        with patch("builtins.input", side_effect=["99", "0"]):
            with patch("sys.stdout", new_callable=StringIO) as output:
                main.main()

        self.assertIn("Invalid option", output.getvalue())

    def test_register_developer(self):
        user_inputs = [
            "DEV101",
            "Sara Ahmed",
            "sara@example.com",
            "Python, Java"
        ]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=StringIO):
                main.register_developer()

        developer = main.workspace.search_developer("DEV101")

        self.assertIsNotNone(developer)
        assert developer is not None
        self.assertEqual(developer.name, "Sara Ahmed")
        self.assertEqual(developer.skills, ["Python", "Java"])

    def test_duplicate_developer_handled(self):
        from models.developer import Developer

        developer = Developer(
            "DEV101",
            "Sara Ahmed",
            "sara@example.com"
        )

        main.workspace.register_developer(developer)

        user_inputs = [
            "DEV101",
            "Sara Ahmed",
            "sara@example.com",
            "Python"
        ]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=StringIO) as output:
                main.register_developer()

        self.assertIn("DevPulse Error", output.getvalue())

    def test_get_optional_date_valid(self):
        with patch("builtins.input", return_value="2026-12-20"):
            result = main.get_optional_date("Due date: ")

        self.assertEqual(result, date(2026, 12, 20))

    def test_get_optional_date_invalid_then_valid(self):
        user_inputs = ["20-12-2026", "2026-12-20"]

        with patch("builtins.input", side_effect=user_inputs):
            with patch("sys.stdout", new_callable=StringIO) as output:
                result = main.get_optional_date("Due date: ")

        self.assertEqual(result, date(2026, 12, 20))
        self.assertIn("Invalid date", output.getvalue())

    def test_get_optional_date_empty(self):
        with patch("builtins.input", return_value=""):
            result = main.get_optional_date("Due date: ")

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
