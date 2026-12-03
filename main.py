
from datetime import date

from models.developer import Developer
from models.manager import Manager
from services.workspace import Workspace
from exceptions import DevPulseError
from utils.decorators import handle_exceptions


workspace = Workspace()


def get_input(prompt):
    return input(prompt).strip()


def get_optional_date(prompt):
    """Get an optional date and retry when the format is invalid."""
    while True:
        value = get_input(prompt)

        if not value:
            return None

        try:
            return date.fromisoformat(value)
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD format.")


def display_menu():
    print("\n" + "=" * 40)
    print("             DEVPULSE")
    print("     Engineering Management CLI")
    print("=" * 40)
    print("1.  Register Developer")
    print("2.  Register Manager")
    print("3.  Create Team")
    print("4.  Add Team Member")
    print("5.  Remove Team Member")
    print("6.  Create Project")
    print("7.  Create Task")
    print("8.  Assign Task")
    print("9.  Update Task Status")
    print("10. Search Developer")
    print("11. Search Project")
    print("12. View Project Progress")
    print("13. Display All Developers")
    print("14. Display All Teams")
    print("15. Display All Projects")
    print("0.  Exit")
    print("=" * 40)


@handle_exceptions
def register_developer():
    developer_id = get_input("Developer ID: ")
    name = get_input("Name: ")
    email = get_input("Email: ")

    skills_input = get_input("Skills (comma-separated): ")
    skills = [
        skill.strip()
        for skill in skills_input.split(",")
        if skill.strip()
    ]

    developer = Developer(developer_id, name, email, skills)
    result = workspace.register_developer(developer)

    print(result)


@handle_exceptions
def register_manager():
    manager_id = get_input("Manager ID: ")
    name = get_input("Name: ")
    email = get_input("Email: ")

    manager = workspace.create_manager(manager_id, name, email)
    print(f"Manager {manager.name} registered successfully.")


@handle_exceptions
def create_team():
    team_id = get_input("Team ID: ")
    name = get_input("Team name: ")
    manager_id = get_input("Manager ID (optional): ")

    manager = None

    if manager_id:
        manager = workspace.search_developer(manager_id)

        if not isinstance(manager, Manager):
            raise DevPulseError("The specified manager does not exist.")

    team = workspace.create_team(team_id, name, manager)

    print(f"Team {team.name} created successfully.")


@handle_exceptions
def add_team_member():
    team_id = get_input("Team ID: ")
    developer_id = get_input("Developer ID: ")

    workspace.add_team_member(team_id, developer_id)

    print("Developer added to team successfully.")


@handle_exceptions
def remove_team_member():
    team_id = get_input("Team ID: ")
    developer_id = get_input("Developer ID: ")

    workspace.remove_team_member(team_id, developer_id)

    print("Developer removed from team successfully.")


@handle_exceptions
def create_project():
    project_id = get_input("Project ID: ")
    name = get_input("Project name: ")
    description = get_input("Description: ")
    team_id = get_input("Team ID: ")

    project = workspace.create_project(
        project_id,
        name,
        description,
        team_id
    )

    print(f"Project {project.name} created successfully.")


@handle_exceptions
def create_task():
    task_id = get_input("Task ID: ")
    title = get_input("Task title: ")
    description = get_input("Description: ")
    priority = get_input("Priority (low/medium/high): ")
    project_id = get_input("Project ID: ")

    due_date = get_optional_date(
        "Due date (YYYY-MM-DD, optional): "
    )

    task = workspace.create_task(
        task_id,
        title,
        description,
        priority,
        due_date,
        project_id
    )

    print(f"Task {task.title} created successfully.")


@handle_exceptions
def assign_task():
    task_id = get_input("Task ID: ")
    developer_id = get_input("Developer ID: ")
    manager_id = get_input("Manager ID: ")

    task = workspace.assign_task(
        task_id,
        developer_id,
        manager_id
    )

    print(f"Task assigned to {task.assigned_developer.name}.")


@handle_exceptions
def update_task_status():
    task_id = get_input("Task ID: ")
    status = get_input(
        "New status (pending/in_progress/completed): "
    )

    workspace.update_task_status(task_id, status)

    print("Task status updated successfully.")


@handle_exceptions
def search_developer():
    developer_id = get_input("Developer ID: ")
    developer = workspace.search_developer(developer_id)

    if developer is None:
        print("Developer not found.")
        return

    developer.display_info()


@handle_exceptions
def search_project():
    project_id = get_input("Project ID: ")
    project = workspace.search_project(project_id)

    if project is None:
        print("Project not found.")
        return

    print(f"\nProject ID: {project.project_id}")
    print(f"Name: {project.name}")
    print(f"Description: {project.description}")
    print(f"Status: {project.status}")
    print(f"Progress: {project.get_progress()}%")


@handle_exceptions
def view_project_progress():
    project_id = get_input("Project ID: ")
    report = workspace.get_project_progress(project_id)

    print("\n--- Project Progress Report ---")
    for key, value in report.items():
        print(f"{key.replace('_', ' ').title()}: {value}")


def display_all_developers():
    developers = workspace.developers.values()

    if not developers:
        print("No developers registered.")
        return

    print("\n--- Developers ---")

    for developer in developers:
        print(
            f"{developer.developer_id} | "
            f"{developer.name} | "
            f"{developer.email}"
        )


def display_all_teams():
    teams = list(workspace.teams.values())

    if not teams:
        print("No teams created.")
        return

    print("\n--- Teams ---")

    for team in teams:
        manager_name = (
            team.manager.name if team.manager else "Unassigned"
        )

        print(
            f"{team.team_id} | {team.name} | "
            f"Manager: {manager_name} | "
            f"Members: {len(team.members)}"
        )


def display_all_projects():
    projects = list(workspace.projects.values())

    if not projects:
        print("No projects created.")
        return

    print("\n--- Projects ---")

    for project in projects:
        print(
            f"{project.project_id} | "
            f"{project.name} | "
            f"Status: {project.status} | "
            f"Progress: {project.get_progress()}%"
        )


def main():
    actions = {
        "1": register_developer,
        "2": register_manager,
        "3": create_team,
        "4": add_team_member,
        "5": remove_team_member,
        "6": create_project,
        "7": create_task,
        "8": assign_task,
        "9": update_task_status,
        "10": search_developer,
        "11": search_project,
        "12": view_project_progress,
        "13": display_all_developers,
        "14": display_all_teams,
        "15": display_all_projects,
    }

    while True:
        display_menu()
        choice = get_input("Select an option: ")

        if choice == "0":
            print("Exiting DevPulse. Goodbye!")
            break

        action = actions.get(choice)

        if action is None:
            print("Invalid option. Please try again.")
            continue

        try:
            action()
        except ValueError as error:
            print(f"Invalid input: {error}")
        except TypeError as error:
            print(f"Invalid input type: {error}")


if __name__ == "__main__":
    main()
