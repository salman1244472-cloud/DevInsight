from .issue import Issue


class IssueManager:
    def __init__(self):
        self.issues = []

    # Add a new issue
    def add_issue(self, issue):
        issue.validate()

        for existing_issue in self.issues:
            if existing_issue.issue_id == issue.issue_id:
                raise ValueError("Issue ID already exists")

        self.issues.append(issue)
        print("Issue added successfully.")

    # Search for an issue
    def search_issue(self, keyword):
        results = []

        for issue in self.issues:
            if (keyword.lower() in issue.title.lower()
                    or keyword.lower() in issue.issue_id.lower()):
                results.append(issue)

        return results

    # Sort issues by priority
    def sort_issues(self):
        priority_order = {
            "High": 1,
            "Medium": 2,
            "Low": 3
        }

        return sorted(
            self.issues,
            key=lambda issue: priority_order[issue.priority]
        )

    # Display all issues
    def display_issues(self):
        if not self.issues:
            print("No issues found.")
            return

        for issue in self.issues:
            print(issue.to_dict())

    # Generate issues summary
    def generate_summary(self):
        total = len(self.issues)

        open_count = 0
        in_progress_count = 0
        closed_count = 0

        for issue in self.issues:
            if issue.status == "Open":
                open_count += 1
            elif issue.status == "In Progress":
                in_progress_count += 1
            elif issue.status == "Closed":
                closed_count += 1

        return {
            "Total Issues": total,
            "Open Issues": open_count,
            "In Progress Issues": in_progress_count,
            "Closed Issues": closed_count
        }