class Task:
    def __init__(self, title, assigned_to, status="Pending"):
        self.title = title
        self.assigned_to = assigned_to  # This links the task to a user
        self.status = status

    def mark_complete(self):
        self.status = "Complete"

    def to_dict(self):
        return {
            "title": self.title,
            "assigned_to": self.assigned_to,
            "status": self.status
        }