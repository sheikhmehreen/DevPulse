from models.developer import Developer


class Team:
    """Represent a development team in DevPulse."""

    def __init__(self, team_id, name, manager=None):

        if not isinstance(team_id, str) or not team_id.strip():
            raise ValueError("Team ID cannot be empty.")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Team name cannot be empty.")

        self.team_id = team_id.strip()
        self.name = name.strip()
        self.members = []
        self.manager = None

        if manager is not None:
            from models.manager import Manager

            if not isinstance(manager, Manager):
                raise TypeError("Team manager must be a Manager.")

            manager.manage_team(self)

    def add_member(self, developer):
        if not isinstance(developer, Developer):
            raise TypeError("Team member must be a Developer.")

        if any(
            member.developer_id == developer.developer_id
            for member in self.members
        ):
            return False

        self.members.append(developer)
        return True

    def remove_member(self, developer):
        if isinstance(developer, str):
            developer_id = developer
        elif isinstance(developer, Developer):
            developer_id = developer.developer_id
        else:
            raise TypeError("Provide a Developer object or developer ID.")

        for member in self.members:
            if member.developer_id == developer_id:
                self.members.remove(member)
                return True

        return False

    def get_members(self):
        return self.members.copy()

    def display_info(self):
        manager_name = (
            self.manager.name if self.manager else "Not assigned"
        )

        print("\n--- Team Information ---")
        print(f"Team ID: {self.team_id}")
        print(f"Team Name: {self.name}")
        print(f"Manager: {manager_name}")
        print(f"Total Members: {len(self.members)}")

        for member in self.members:
            print(f"- {member.name}")