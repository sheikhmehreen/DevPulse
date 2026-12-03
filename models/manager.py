from models.developer import Developer


class Manager(Developer):
    """Represent a manager in DevPulse."""

    def __init__(self, developer_id, name, email, skills=None):
        super().__init__(developer_id, name, email, skills)

        self.managed_teams = []

    def manage_team(self, team):
        from models.team import Team

        if not isinstance(team, Team):
            raise TypeError("Expected a Team object.")

        if team in self.managed_teams:
            return False

        if team.manager is not None:
            team.manager.remove_team(team)

        setattr(team, "manager", self)
        self.managed_teams.append(team)

        return True

    def remove_team(self, team):
        if team not in self.managed_teams:
            return False

        self.managed_teams.remove(team)

        if team.manager is self:
            team.manager = None

        return True

    def assign_task(self, task, developer):
        from models.task import Task

        if not isinstance(task, Task):
            raise TypeError("Expected a Task object.")

        if not isinstance(developer, Developer):
            raise TypeError("Expected a Developer object.")

        task.assign_to(developer)
        return True

    def monitor_project(self, project):
        from models.project import Project

        if not isinstance(project, Project):
            raise TypeError("Expected a Project object.")

        return project.get_progress()