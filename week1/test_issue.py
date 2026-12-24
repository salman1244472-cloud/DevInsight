import unittest

from .issue import Issue
from .issue_manager import IssueManager


class TestIssue(unittest.TestCase):

    def test_empty_title(self):
        issue = Issue("106", "", "High", "Open")

        with self.assertRaises(ValueError):
            issue.validate()

    def test_invalid_priority(self):
        issue = Issue("107", "Login error", "Urgent", "Open")

        with self.assertRaises(ValueError):
            issue.validate()

    def test_invalid_status(self):
        issue = Issue("108", "Login error", "High", "Pending")

        with self.assertRaises(ValueError):
            issue.validate()

    def test_duplicate_id(self):
        manager = IssueManager()

        first_issue = Issue("109", "Login error", "High", "Open")
        second_issue = Issue("109", "Database error", "Low", "Open")

        manager.add_issue(first_issue)

        with self.assertRaises(ValueError):
            manager.add_issue(second_issue)

    def test_empty_issue_id(self):
        issue = Issue("", "Login error", "High", "Open")

        with self.assertRaises(ValueError):
            issue.validate()

    def test_title_with_spaces(self):
        issue = Issue("110", "   ", "High", "Open")

        with self.assertRaises(ValueError):
            issue.validate()


    def test_search_no_results(self):
        manager = IssueManager()

        results = manager.search_issue("Unknown")

        self.assertEqual(results, [])

    def test_empty_summary(self):
        manager = IssueManager()

        summary = manager.generate_summary()

        self.assertEqual(summary, {
            "Total Issues": 0,
            "Open Issues": 0,
            "In Progress Issues": 0,
            "Closed Issues": 0
        })


if __name__ == "__main__":
    unittest.main()