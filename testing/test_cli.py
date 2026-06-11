import pytest
import os
import json
from models.user import User
from models.project import Project
from models.task import Task
from utils.file_handler import save_data, load_data

# 1. Test OOP Relationships
def test_user_project_relationship():
    user = User("Alex", "alex@example.com")
    project = Project("CLI Tool", "Description", "2026-12-31", user.email)
    task = Task("Implement Add Task", "Alex")
    
    project.add_task(task)
    
    assert len(project.tasks) == 1
    assert project.user_owner == user.email
    assert project.tasks[0].title == "Implement Add Task"

# 2. Test File Persistence (JSON I/O)
def test_persistence(tmp_path):
    d = tmp_path / "data"
    d.mkdir()
    f = d / "test_users.json"
    
    test_data = [{"name": "Alex", "email": "alex@example.com"}]
    save_data("test_users.json", test_data) # Ensure your handler uses the path
    
    loaded = load_data("test_users.json")
    assert loaded == test_data

# 3. Test CLI Subcommands (Using subprocess)
import subprocess
def test_cli_add_user():
    # Simulate: python3 main.py add-user --name "Test" --email "t@t.com"
    result = subprocess.run(
        ["python3", "main.py", "add-user", "--name", "Test", "--email", "t@t.com"],
        capture_output=True, text=True
    )
    assert result.returncode == 0
    assert "Success" in result.stdout