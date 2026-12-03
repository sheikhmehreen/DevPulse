
from models.developer import Developer
from models.manager import Manager
from models.team import Team
from models.project import Project
from models.task import Task

from exceptions import (
    DuplicateIDError,
    RecordNotFoundError,
)


class Workspace:
    """Central management system for DevPulse."""

    def __init__(self):
        self.developers = {}
        self.teams = {}
        self.projects = {}
        self.tasks = {}

    # Developer management

    def register_developer(self, developer):
        if not isinstance(developer, Developer):
            raise TypeError("Expected a Developer object.")

        developer_id = developer.developer_id

        if developer_id in self.developers:
            raise DuplicateIDError(
                f"Developer ID '{developer_id}' already exists."
            )

        self.developers[developer_id] = developer
        return developer

    def create_manager(self, developer_id, name, email, skills=None):
        manager = Manager(developer_id, name, email, skills)
        self.register_developer(manager)
        return manager

    def search_developer(self, search_term):
        if not isinstance(search_term, str):
            raise TypeError("Search term must be a string.")

        search_term = search_term.strip().lower()

        for developer in self.developers.values():
            if (
                developer.developer_id.lower() == search_term
                or developer.name.lower() == search_term
                or developer.email.lower() == search_term
            ):
                return developer

        return None

    def get_all_developers(self):
        return list(self.developers.values())

    # Team management

    def create_team(self, team_id, name, manager=None):
        if team_id in self.teams:
            raise DuplicateIDError(
                f"Team ID '{team_id}' already exists."
            )

        if manager is not None:
            if not isinstance(manager, Manager):
                raise TypeError("Team manager must be a Manager.")

            if manager.developer_id not in self.developers:
                raise RecordNotFoundError("Manager is not registered.")

        team = Team(team_id, name, manager)
        self.teams[team.team_id] = team

        return team

    def add_team_member(self, team_id, developer_id):
        team = self.teams.get(team_id)
        developer = self.developers.get(developer_id)

        if team is None:
            raise RecordNotFoundError(
                f"Team '{team_id}' not found."
            )

        if developer is None:
            raise RecordNotFoundError(
                f"Developer '{developer_id}' not found."
            )

        return team.add_member(developer)

    def remove_team_member(self, team_id, developer_id):
        team = self.teams.get(team_id)

        if team is None:
            raise RecordNotFoundError(
                f"Team '{team_id}' not found."
            )

        return team.remove_member(developer_id)

    # Project management

    def create_project(
        self,
        project_id,
        name,
        description,
        team_id,
        status="planned"
    ):
        if project_id in self.projects:
            raise DuplicateIDError(
                f"Project ID '{project_id}' already exists."
            )

        team = self.teams.get(team_id)

        if team is None:
            raise RecordNotFoundError(
                f"Team '{team_id}' not found."
            )

        project = Project(
            project_id,
            name,
            description,
            team,
            status
        )

        self.projects[project.project_id] = project
        return project

    def search_project(self, search_term):
        if not isinstance(search_term, str):
            raise TypeError("Search term must be a string.")

        search_term = search_term.strip().lower()

        for project in self.projects.values():
            if (
                project.project_id.lower() == search_term
                or project.name.lower() == search_term
            ):
                return project

        return None

    def get_all_projects(self):
        return list(self.projects.values())

    # Task management

    def create_task(
        self,
        task_id,
        title,
        description,
        priority="medium",
        due_date=None,
        project_id=None
    ):
        if task_id in self.tasks:
            raise DuplicateIDError(
                f"Task ID '{task_id}' already exists."
            )

        project = None

        if project_id is not None:
            project = self.projects.get(project_id)

            if project is None:
                raise RecordNotFoundError(
                    f"Project '{project_id}' not found."
                )

        task = Task(
            task_id,
            title,
            description,
            priority,
            due_date=due_date
        )

        if project is not None:
            project.add_task(task)

        self.tasks[task.task_id] = task
        return task

    def assign_task(self, task_id, developer_id, manager_id=None):
        task = self.tasks.get(task_id)
        developer = self.developers.get(developer_id)

        if task is None:
            raise RecordNotFoundError(
                f"Task '{task_id}' not found."
            )

        if developer is None:
            raise RecordNotFoundError(
                f"Developer '{developer_id}' not found."
            )

        if manager_id is not None:
            manager = self.developers.get(manager_id)

            if not isinstance(manager, Manager):
                raise RecordNotFoundError(
                    f"Manager '{manager_id}' not found."
                )

            manager.assign_task(task, developer)
        else:
            task.assign_to(developer)

        return task

    def update_task_status(self, task_id, new_status):
        task = self.tasks.get(task_id)

        if task is None:
            raise RecordNotFoundError(
                f"Task '{task_id}' not found."
            )

        return task.update_status(new_status)

    def search_task(self, task_id):
        return self.tasks.get(task_id)

    # Project progress reporting

    def get_project_progress(self, project_id):
        project = self.projects.get(project_id)

        if project is None:
            raise RecordNotFoundError(
                f"Project '{project_id}' not found."
            )

        return {
            "project_id": project.project_id,
            "project_name": project.name,
            "status": project.status,
            "total_tasks": len(project.tasks),
            "completed_tasks": sum(
                task.status == "completed"
                for task in project.tasks
            ),
            "progress": project.get_progress()
        }

    def display_project_report(self, project_id):
        report = self.get_project_progress(project_id)

        print("\n--- Project Progress Report ---")
        print(f"Project ID: {report['project_id']}")
        print(f"Project Name: {report['project_name']}")
        print(f"Status: {report['status']}")
        print(f"Total Tasks: {report['total_tasks']}")
        print(f"Completed Tasks: {report['completed_tasks']}")
        print(f"Progress: {report['progress']}%")

        return report
