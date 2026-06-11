Project Management CLI Tool
A professional-grade command-line interface (CLI) application built with Python for managing users, projects, and tasks. This tool features object-oriented design, robust data persistence, and a modern, formatted terminal interface.

1. Features
User Management: Create and list users.

Project Tracking: Associate projects with specific users.

Task Assignment: Manage tasks within projects with status tracking.

Persistence: All data is saved and loaded from local JSON files.

Modern UI: Utilizes the rich library for high-quality terminal tables and feedback.

Modular Design: Clean separation of concerns between CLI logic, data models, and utility handlers.

2. Setup Instructions
Clone the Repository:

Bash
git clone <your-repo-url>
cd <repo-name>
Create a Virtual Environment:

Bash
python3 -m venv venv
source venv/bin/activate
Install Dependencies:

Bash
pip install -r requirements.txt
3. How to Run CLI Commands
The tool uses subcommands for clean navigation:

Add a User:

Bash
python main.py add-user --name "Alex" --email "alex@example.com"
List Users:

Bash
python main.py list-users
Add a Project:

Bash
python main.py add-project --user "alex@example.com" --title "CLI Tool" --description "Building a Python CLI" --due "2026-12-31"
Add a Task:

Bash
python main.py add-task --project "CLI Tool" --title "Implement logic" --assigned-to "Alex"
4. Known Issues
The system search is currently case-sensitive.

Data integrity requires that users must be added before they can be assigned projects.

5. Project Structure
Plaintext
project_manager/
├── main.py              # CLI entry point and command routing
├── data/                # JSON storage directory
├── models/              # Class definitions (User, Project, Task)
├── utils/               # File I/O and helper functions
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
Important Final Step:
Before you commit and push this README.md, ensure you have generated your requirements.txt file so the grader can see your dependencies:

Bash
pip freeze > requirements.txt
This README covers all the criteria requested in your rubric, including setup, usage, and project overview. You are now ready to commit and push your repository.