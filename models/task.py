from datetime import date
from models.developer import Developer


class Task:
    """Represent an engineering task in DevPulse."""

    VALID_PRIORITIES = ("low", "medium", "high")
    VALID_STATUSES = ("pending", "in_progress", "completed")

    def __init__(
        self,
        task_id,
        title,
        description,
        priority="medium",
        status="pending",
        due_date=None,
        assigned_developer=None
    ):

        if not isinstance(task_id, str) or not task_id.strip():
            raise ValueError("Task ID cannot be empty.")

        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title cannot be empty.")

        if not isinstance(description, str):
            raise TypeError("Task description must be a string.")

        if not isinstance(priority, str):
            raise TypeError("Priority must be a string.")

        priority = priority.strip().lower()

        if priority not in self.VALID_PRIORITIES:
            raise ValueError("Invalid task priority.")

        if not isinstance(status, str):
            raise TypeError("Status must be a string.")

        status = status.strip().lower()

        if status not in self.VALID_STATUSES:
            raise ValueError("Invalid task status.")

        if due_date is not None and not isinstance(due_date, date):
            raise TypeError("Due date must be a datetime.date object.")

        self.task_id = task_id.strip()
        self.title = title.strip()
        self.description = description.strip()
        self.priority = priority
        self.status = status
        self.due_date = due_date
        self.assigned_developer = None

        if assigned_developer is not None:
            self.assign_to(assigned_developer)

    def assign_to(self, developer):
        if not isinstance(developer, Developer):
            raise TypeError("Task must be assigned to a Developer.")

        if self.assigned_developer is developer:
            return False

        if self.assigned_developer is not None:
            old_tasks = self.assigned_developer.assigned_tasks

            if self in old_tasks:
                old_tasks.remove(self)

        self.assigned_developer = developer

        if self not in developer.assigned_tasks:
            developer.assigned_tasks.append(self)

        return True

    def update_status(self, new_status):
        if not isinstance(new_status, str):
            raise TypeError("Status must be a string.")

        new_status = new_status.strip().lower()

        if new_status not in self.VALID_STATUSES:
            raise ValueError("Invalid task status.")

        self.status = new_status
        return True

    def display_info(self):
        developer_name = (
            self.assigned_developer.name
            if self.assigned_developer
            else "Unassigned"
        )

        print("\n--- Task Information ---")
        print(f"Task ID: {self.task_id}")
        print(f"Title: {self.title}")
        print(f"Description: {self.description}")
        print(f"Priority: {self.priority}")
        print(f"Status: {self.status}")
        print(f"Due Date: {self.due_date or 'Not specified'}")
        print(f"Assigned Developer: {developer_name}")