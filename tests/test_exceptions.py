
import unittest

from models.developer import Developer
from models.manager import Manager
from services.workspace import Workspace

from exceptions import (
    DuplicateIDError,
    RecordNotFoundError,
)


class TestWorkspaceExceptions(unittest.TestCase):

    def setUp(self):
        self.workspace = Workspace()

        self.developer = Developer(
            "DEV001",
            "Ali Ahmed",
            "ali@example.com"
        )

        self.workspace.register_developer(self.developer)

    def test_duplicate_developer_registration(self):
        with self.assertRaises(DuplicateIDError):
            self.workspace.register_developer(self.developer)

    def test_duplicate_manager_registration(self):
        self.workspace.create_manager(
            "MGR001",
            "Sara Ahmed",
            "sara@example.com"
        )

        with self.assertRaises(DuplicateIDError):
            self.workspace.create_manager(
                "MGR001",
                "Sara Ahmed",
                "sara@example.com"
            )

    def test_duplicate_team_creation(self):
        self.workspace.create_team("TEAM001", "Backend")

        with self.assertRaises(DuplicateIDError):
            self.workspace.create_team("TEAM001", "Frontend")

    def test_missing_team_when_adding_member(self):
        with self.assertRaises(RecordNotFoundError):
            self.workspace.add_team_member("TEAM999", "DEV001")

    def test_missing_developer_when_adding_member(self):
        self.workspace.create_team("TEAM001", "Backend")

        with self.assertRaises(RecordNotFoundError):
            self.workspace.add_team_member("TEAM001", "DEV999")

    def test_missing_team_when_creating_project(self):
        with self.assertRaises(RecordNotFoundError):
            self.workspace.create_project(
                "PROJ001",
                "DevPulse",
                "Management application",
                "TEAM999"
            )

    def test_missing_task_when_assigning(self):
        with self.assertRaises(RecordNotFoundError):
            self.workspace.assign_task("TASK999", "DEV001")

    def test_missing_project_progress(self):
        with self.assertRaises(RecordNotFoundError):
            self.workspace.get_project_progress("PROJ999")


if __name__ == "__main__":
    unittest.main()
