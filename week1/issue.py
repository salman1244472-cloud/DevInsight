class Issue:
    def __init__(self, issue_id, title, priority, status):
        self.issue_id = issue_id
        self.title = title
        self.priority = priority
        self.status = status

    def validate(self):
        if not self.issue_id:
            raise ValueError("Issue ID is required")

        if not self.title or not self.title.strip():
            raise ValueError("Issue title is required")

        if self.priority not in ["Low", "Medium", "High"]:
            raise ValueError("Invalid priority")

        if self.status not in ["Open", "In Progress", "Closed"]:
            raise ValueError("Invalid status")

        return True

    def to_dict(self):
        return {
            "issue_id": self.issue_id,
            "title": self.title,
            "priority": self.priority,
            "status": self.status
        }