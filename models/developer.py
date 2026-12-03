
class Developer:
    """Represent a software developer in DevPulse."""

    def __init__(self, developer_id, name, email, skills=None):

        # Validate developer ID
        if not isinstance(developer_id, str) or not developer_id.strip():
            raise ValueError("Developer ID cannot be empty.")

        # Validate developer name
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Developer name cannot be empty.")

        # Validate email
        if not isinstance(email, str) or "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("Please provide a valid email address.")

        # Validate skills
        if skills is not None and not isinstance(skills, list):
            raise TypeError("Skills must be provided as a list.")

        # Initialize attributes
        self.developer_id = developer_id.strip()
        self.name = name.strip()
        self.email = email.strip()
        self.skills = []

        self.assigned_tasks = []

        # Add initial skills through the validation method
        if skills:
            for skill in skills:
                self.add_skill(skill)

    def register(self):
        """Confirm that the developer has been registered."""
        return f"Developer {self.name} registered successfully."

    def add_skill(self, skill):
        """Add a technical skill to the developer."""

        if not isinstance(skill, str) or not skill.strip():
            raise ValueError("Skill cannot be empty.")

        skill = skill.strip()

        if skill.lower() in [existing.lower() for existing in self.skills]:
            return False

        self.skills.append(skill)
        return True

    def remove_skill(self, skill):
        """Remove an existing technical skill."""

        if not isinstance(skill, str) or not skill.strip():
            raise ValueError("Skill cannot be empty.")

        for existing_skill in self.skills:
            if existing_skill.lower() == skill.strip().lower():
                self.skills.remove(existing_skill)
                return True

        return False

    def display_info(self):
        """Display developer information."""

        print("\n--- Developer Information ---")
        print(f"Developer ID: {self.developer_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")

        print("Skills:", ", ".join(self.skills) if self.skills else "None")

        print("Assigned Tasks:", len(self.assigned_tasks))
