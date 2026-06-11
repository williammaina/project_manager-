class Project:
    def __init__(self, title, description, due_date, user_owner):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.user_owner = user_owner  # Links project to a user
        self.tasks = []  # List of Task objects

    def add_task(self, task):
        self.tasks.append(task)

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "user_owner": self.user_owner,
            "tasks": [t.to_dict() for t in self.tasks]
        }