# DevPulse

**DevPulse** is a Python-based command-line engineering management application designed to help manage developers, teams, projects, and tasks.

The project demonstrates object-oriented programming, modular architecture, exception handling, and interactive CLI development in Python.

## Features

- Register developers and managers
- Create and manage teams
- Add and remove developers from teams
- Create and manage projects
- Create tasks with priorities and optional due dates
- Assign tasks to developers through managers
- Update task statuses
- Search for developers and projects
- View project progress reports
- Display registered developers, teams, and projects
- Handle invalid input and application-specific exceptions

## Technologies Used

- **Language:** Python 3
- **Testing:** Python `unittest`
- **Storage:** In-memory collections
- **Version Control:** Git and GitHub

## Object-Oriented Programming Concepts

DevPulse applies the following OOP concepts:

| Concept | Implementation |
|---|---|
| Classes and Objects | Developer, Manager, Team, Project, Task, Workspace |
| Encapsulation | Managing object data through class methods |
| Inheritance | Manager inherits from Developer |
| Polymorphism | Specialized manager behavior through inheritance |
| Abstraction | Separating application operations from CLI interaction |
| Composition | Projects contain tasks; teams contain members |

Additional Python concepts include:

- Lists, dictionaries, and collections
- Functions and modules
- Custom exceptions
- Decorators
- Input validation
- Unit testing

## Project Structure

```text
devpulse/
│
├── main.py
│
├── models/
│   ├── __init__.py
│   ├── developer.py
│   ├── manager.py
│   ├── team.py
│   ├── project.py
│   └── task.py
│
├── services/
│   ├── __init__.py
│   └── workspace.py
│
├── exceptions/
│   ├── __init__.py
│   └── devpulse_exceptions.py
│
├── utils/
│   ├── __init__.py
│   └── decorators.py
│
├── tests/
│   ├── __init__.py
│   ├── test_devpulse.py
│   ├── test_developer_validation.py
│   ├── test_exceptions.py
│   └── test_cli.py
│
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

Replace `<your-repository-url>` with your GitHub repository URL.

### 2. Navigate to the project directory

```bash
cd devpulse
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

No external Python packages are currently required.

## Running the Application

Start DevPulse using:

```bash
python main.py
```

The interactive menu provides access to all available management operations.

## Example Workflow

A typical workflow:

1. Register a developer.
2. Register a manager.
3. Create a team and assign its manager.
4. Add the developer to the team.
5. Create a project for the team.
6. Create tasks for the project.
7. Assign tasks to developers.
8. Update task statuses.
9. View the project progress report.

Project progress is calculated from completed tasks.

## Running Tests

Run the complete test suite:

```bash
python -m unittest discover -s tests -v
```

Run CLI-specific tests:

```bash
python -m unittest tests.test_cli -v
```

The test suite uses Python's built-in `unittest` framework.

## Current Limitations

DevPulse v0.1 is an initial CLI-based implementation.

- Data is stored in memory using Python collections.
- All application data is lost when the program exits.
- No database integration is implemented.
- No web interface or REST API is available.
- The application is designed for local command-line usage.

## Future Improvements

Potential future development includes:

- Persistent database storage
- REST API using FastAPI
- PostgreSQL integration
- Authentication and authorization
- Web-based management dashboard
- Advanced reporting and analytics

## Version

**DevPulse v0.1**

Initial command-line implementation focused on core engineering management functionality and object-oriented programming principles.

## License

This project is currently intended for educational and portfolio purposes. Add a license if you plan to distribute or reuse it publicly.