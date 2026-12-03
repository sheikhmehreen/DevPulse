
import unittest

from models.developer import Developer


class TestDeveloperValidation(unittest.TestCase):

    # Test 1: Invalid constructor inputs
    def test_invalid_constructor_inputs(self):

        with self.assertRaises(ValueError):
            Developer("", "Ali", "ali@example.com")

        with self.assertRaises(ValueError):
            Developer("DEV001", "", "ali@example.com")

        with self.assertRaises(ValueError):
            Developer("DEV001", "Ali", "invalid-email")

    # Test 2: Invalid skills input
    def test_invalid_skills_type(self):

        with self.assertRaises(TypeError):
            Developer(
                "DEV001",
                "Ali",
                "ali@example.com",
                "Python"
            )

    # Test 3: Independent developer skill lists
    def test_independent_developer_skills(self):

        developer_one = Developer(
            "DEV001", "Ali", "ali@example.com"
        )

        developer_two = Developer(
            "DEV002", "Sara", "sara@example.com"
        )

        developer_one.add_skill("Python")

        self.assertEqual(developer_one.skills, ["Python"])
        self.assertEqual(developer_two.skills, [])

    # Test 4: Removing a nonexistent skill
    def test_remove_nonexistent_skill(self):

        developer = Developer(
            "DEV001", "Ali", "ali@example.com"
        )

        result = developer.remove_skill("Java")

        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
