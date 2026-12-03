import unittest
from datetime import date

from models.developer import Developer
from models.manager import Manager
from models.team import Team
from models.task import Task
from models.project import Project
from services.workspace import Workspace


class TestManager(unittest.TestCase):

    def setUp(self):
        self.manager = Manager(
            "MGR001",
            "Ali",
            "ali@example.com"
        )

        self.team = Team("TEAM001", "Backend Team")

    def test_manager_inherits_developer(self):
        self.assertIsInstance(self.manager, Developer)

    def test_manager_can_manage_team(self):
        result = self.manager.manage_team(self.team)

        self.assertTrue(result)
        self.assertEqual(self.team.manager, self.manager)
        self.assertIn(self.team, self.manager.managed_teams)

    def test_manager_cannot_add_same_team_twice(self):
        self.manager.manage_team(self.team)

        result = self.manager.manage_team(self.team)

        self.assertFalse(result)

    def test_manager_can_remove_team(self):
        self.manager.manage_team(self.team)

        result = self.manager.remove_team(self.team)

        self.assertTrue(result)
        self.assertIsNone(self.team.manager)

    def test_manager_cannot_manage_invalid_object(self):
        with self.assertRaises(TypeError):
            self.manager.manage_team("Backend Team")


class TestTeam(unittest.TestCase):

    def setUp(self):
        self.manager = Manager(
            "MGR001", "Ali", "ali@example.com"
        )

        self.developer = Developer(
            "DEV001", "Sara", "sara@example.com"
        )

        self.team = Team(
            "TEAM001", "Backend Team", self.manager
        )

    def test_add_member(self):
        result = self.team.add_member(self.developer)

        self.assertTrue(result)
        self.assertEqual(len(self.team.members), 1)

    def test_prevent_duplicate_members(self):
        self.team.add_member(self.developer)

        result = self.team.add_member(self.developer)

        self.assertFalse(result)
        self.assertEqual(len(self.team.members), 1)

    def test_remove_member(self):
        self.team.add_member(self.developer)

        result = self.team.remove_member("DEV001")

        self.assertTrue(result)
        self.assertEqual(len(self.team.members), 0)

    def test_remove_nonexistent_member(self):
        result = self.team.remove_member("DEV999")

        self.assertFalse(result)

    def test_invalid_member(self):
        with self.assertRaises(TypeError):
            self.team.add_member("Sara")

    def test_get_members(self):
        self.team.add_member(self.developer)

        members = self.team.get_members()

        self.assertEqual(len(members), 1)
        self.assertIsNot(members, self.team.members)


class TestTask(unittest.TestCase):

    def setUp(self):
        self.developer = Developer(
            "DEV001", "Sara", "sara@example.com"
        )

        self.task = Task(
            "TASK001",
            "Build API",
            "Create authentication API",
            "high",
            due_date=date(2026, 12, 20)
        )

    def test_task_creation(self):
        self.assertEqual(self.task.task_id, "TASK001")
        self.assertEqual(self.task.priority, "high")
        self.assertEqual(self.task.status, "pending")

    def test_task_assignment(self):
        result = self.task.assign_to(self.developer)

        self.assertTrue(result)
        self.assertEqual(
            self.task.assigned_developer,
            self.developer
        )
        self.assertIn(
            self.task,
            self.developer.assigned_tasks
        )

    def test_task_reassignment(self):
        second_developer = Developer(
            "DEV002", "Ahmed", "ahmed@example.com"
        )

        self.task.assign_to(self.developer)
        self.task.assign_to(second_developer)

        self.assertNotIn(
            self.task,
            self.developer.assigned_tasks
        )

        self.assertIn(
            self.task,
            second_developer.assigned_tasks
        )

    def test_update_task_status(self):
        result = self.task.update_status("completed")

        self.assertTrue(result)
        self.assertEqual(self.task.status, "completed")

    def test_invalid_task_status(self):
        with self.assertRaises(ValueError):
            self.task.update_status("invalid")

    def test_invalid_priority(self):
        with self.assertRaises(ValueError):
            Task(
                "TASK002",
                "Build API",
                "Description",
                "urgent"
            )

    def test_invalid_due_date(self):
        with self.assertRaises(TypeError):
            Task(
                "TASK003",
                "Build API",
                "Description",
                due_date="2026-12-20"
            )

    def test_invalid_assignment(self):
        with self.assertRaises(TypeError):
            self.task.assign_to("Sara")


class TestProject(unittest.TestCase):

    def setUp(self):
        self.team = Team("TEAM001", "Backend Team")

        self.project = Project(
            "PROJ001",
            "DevPulse",
            "Engineering management platform",
            self.team
        )

        self.task_one = Task(
            "TASK001", "Task One", "Description"
        )

        self.task_two = Task(
            "TASK002", "Task Two", "Description"
        )

    def test_project_creation(self):
        self.assertEqual(self.project.project_id, "PROJ001")
        self.assertEqual(self.project.name, "DevPulse")
        self.assertEqual(self.project.status, "planned")

    def test_add_task(self):
        result = self.project.add_task(self.task_one)

        self.assertTrue(result)
        self.assertEqual(len(self.project.tasks), 1)

    def test_prevent_duplicate_tasks(self):
        self.project.add_task(self.task_one)

        result = self.project.add_task(self.task_one)

        self.assertFalse(result)
        self.assertEqual(len(self.project.tasks), 1)

    def test_remove_task(self):
        self.project.add_task(self.task_one)

        result = self.project.remove_task("TASK001")

        self.assertTrue(result)
        self.assertEqual(len(self.project.tasks), 0)

    def test_empty_project_progress(self):
        self.assertEqual(self.project.get_progress(), 0.0)

    def test_project_progress_calculation(self):
        self.project.add_task(self.task_one)
        self.project.add_task(self.task_two)

        self.task_one.update_status("completed")

        self.assertEqual(self.project.get_progress(), 50.0)

    def test_project_status_update(self):
        result = self.project.update_status("active")

        self.assertTrue(result)
        self.assertEqual(self.project.status, "active")

    def test_invalid_project_status(self):
        with self.assertRaises(ValueError):
            self.project.update_status("invalid")


class TestWorkspace(unittest.TestCase):

    def setUp(self):
        self.workspace = Workspace()

        self.manager = self.workspace.create_manager(
            "MGR001",
            "Ali",
            "ali@example.com"
        )

        self.developer = Developer(
            "DEV001",
            "Sara",
            "sara@example.com"
        )

        self.workspace.register_developer(self.developer)

        self.team = self.workspace.create_team(
            "TEAM001",
            "Backend Team",
            self.manager
        )

        self.workspace.add_team_member(
            "TEAM001",
            "DEV001"
        )

        self.project = self.workspace.create_project(
            "PROJ001",
            "DevPulse",
            "Engineering platform",
            "TEAM001"
        )

    def test_developer_registration(self):
        self.assertIn(
            "DEV001",
            self.workspace.developers
        )

    def test_duplicate_developer_registration(self):
        with self.assertRaises(ValueError):
            self.workspace.register_developer(self.developer)

    def test_manager_registration(self):
        self.assertIn(
            "MGR001",
            self.workspace.developers
        )

        self.assertIsInstance(
            self.workspace.developers["MGR001"],
            Manager
        )

    def test_team_creation(self):
        self.assertIn(
            "TEAM001",
            self.workspace.teams
        )

    def test_add_team_member(self):
        self.assertIn(
            self.developer,
            self.team.members
        )

    def test_project_creation(self):
        self.assertIn(
            "PROJ001",
            self.workspace.projects
        )

    def test_task_creation(self):
        task = self.workspace.create_task(
            "TASK001",
            "Build API",
            "Create authentication API",
            "high",
            project_id="PROJ001"
        )

        self.assertIn("TASK001", self.workspace.tasks)
        self.assertIn(task, self.project.tasks)

    def test_task_assignment(self):
        self.workspace.create_task(
            "TASK001",
            "Build API",
            "Create authentication API",
            project_id="PROJ001"
        )

        task = self.workspace.assign_task(
            "TASK001",
            "DEV001",
            "MGR001"
        )

        self.assertEqual(
            task.assigned_developer,
            self.developer
        )

    def test_task_status_update(self):
        self.workspace.create_task(
            "TASK001",
            "Build API",
            "Create authentication API",
            project_id="PROJ001"
        )

        self.workspace.update_task_status(
            "TASK001",
            "completed"
        )

        self.assertEqual(
            self.workspace.tasks["TASK001"].status,
            "completed"
        )

    def test_developer_search(self):
        result = self.workspace.search_developer("Sara")

        self.assertEqual(result, self.developer)

    def test_project_search(self):
        result = self.workspace.search_project("DevPulse")

        self.assertEqual(result, self.project)

    def test_missing_developer_search(self):
        result = self.workspace.search_developer("Unknown")

        self.assertIsNone(result)

    def test_missing_project_search(self):
        result = self.workspace.search_project("Unknown")

        self.assertIsNone(result)

    def test_project_progress_report(self):
        task_one = self.workspace.create_task(
            "TASK001",
            "Build API",
            "Create authentication API",
            project_id="PROJ001"
        )

        self.workspace.create_task(
            "TASK002",
            "Build UI",
            "Create frontend UI",
            project_id="PROJ001"
        )

        task_one.update_status("completed")

        report = self.workspace.get_project_progress("PROJ001")

        self.assertEqual(report["total_tasks"], 2)
        self.assertEqual(report["completed_tasks"], 1)
        self.assertEqual(report["progress"], 50.0)

    def test_missing_team(self):
        with self.assertRaises(ValueError):
            self.workspace.create_project(
                "PROJ002",
                "Unknown Project",
                "Description",
                "UNKNOWN"
            )

    def test_missing_task(self):
        with self.assertRaises(ValueError):
            self.workspace.update_task_status(
                "UNKNOWN",
                "completed"
            )

    def test_missing_project_report(self):
        with self.assertRaises(ValueError):
            self.workspace.get_project_progress("UNKNOWN")


if __name__ == "__main__":
    unittest.main()