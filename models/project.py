from models.team import Team
from models.task import Task


class Project:
    """Represent a software project in DevPulse."""

    VALID_STATUSES = ("planned", "active", "completed", "on_hold")

    def __init__(
        self,
        project_id,
        name,
        description,
        team,
        status="planned"
    ):

        if not isinstance(project_id, str) or not project_id.strip():
            raise ValueError("Project ID cannot be empty.")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Project name cannot be empty.")

        if not isinstance(description, str):
            raise TypeError("Description must be a string.")

        if not isinstance(team, Team):
            raise TypeError("Project must have an assigned Team.")

        if not isinstance(status, str):
            raise TypeError("Project status must be a string.")

        status = status.strip().lower()

        if status not in self.VALID_STATUSES:
            raise ValueError("Invalid project status.")

        self.project_id = project_id.strip()
        self.name = name.strip()
        self.description = description.strip()
        self.team = team
        self.status = status
        self.tasks = []

    def add_task(self, task):
        if not isinstance(task, Task):
            raise TypeError("Expected a Task object.")

        if any(
            existing.task_id == task.task_id
            for existing in self.tasks
        ):
            return False

        self.tasks.append(task)
        return True

    def remove_task(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                self.tasks.remove(task)
                return True

        return False

    def update_status(self, new_status):
        if not isinstance(new_status, str):
            raise TypeError("Status must be a string.")

        new_status = new_status.strip().lower()

        if new_status not in self.VALID_STATUSES:
            raise ValueError("Invalid project status.")

        self.status = new_status
        return True

    def get_progress(self):
        if not self.tasks:
            return 0.0

        completed_tasks = sum(
            task.status == "completed"
            for task in self.tasks
        )

        return round(
            (completed_tasks / len(self.tasks)) * 100,
            2
        )

    def display_info(self):
        print("\n--- Project Information ---")
        print(f"Project ID: {self.project_id}")
        print(f"Project Name: {self.name}")
        print(f"Description: {self.description}")
        print(f"Team: {self.team.name}")
        print(f"Status: {self.status}")
        print(f"Total Tasks: {len(self.tasks)}")
        print(f"Progress: {self.get_progress()}%")