
from models.developer import Developer

# Create a developer
developer = Developer("DEV001", "Ali", "ali@example.com", "Python")

# Test registration
print(developer.register())

# Test adding a skill
print(developer.add_skill("FastAPI"))

# Test duplicate skill
print(developer.add_skill("python"))

# Test removing a skill
print(developer.remove_skill("SQL"))

# Display developer information
developer.display_info()
