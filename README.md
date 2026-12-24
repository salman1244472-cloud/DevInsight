# DevInsight AI Lite

## Week 1 - Python Issue Processing Utility

### 1. Project Description

DevInsight AI Lite is a Python-based issue management utility.

The system allows users to:
- Display all issues.
- Search for issues by ID or title.
- Sort issues by priority.
- Generate a summary of issue statuses.
- Validate issue data before adding it.

### 2. Technologies Used

- Python 3
- JSON
- Object-Oriented Programming
- Python unittest

### 3. Project Structure

```text
DevInsight/
│

│
├── README├── week1/
│   ├── __init__.py
│   ├── main.py
│   ├── issue.py
│   ├── issue_manager.py
│   ├── sample_data.json
│   └── test_issue.py.md
└── requirements.txt
### 4. Setup Instructions

1. Install Python 3.
2. Open the project folder in VS Code.
3. Create a virtual environment:

   python -m venv venv

4. Activate the virtual environment.

### 5. How to Run

Run the application using:

python -m week1.main

### 6. How to Run Tests

Run the unit tests using:

python -m unittest week1.test_issue -v

### 7. Testing

The project includes unit tests for:

- Empty issue ID.
- Empty issue title.
- Invalid priority.
- Invalid status.
- Duplicate issue ID.
- Searching with no results.
- Empty issue summary.

### 8. Big-O Complexity

- Searching issues: O(n)
- Sorting issues: O(n log n)
- Generating summary: O(n)

Where n represents the number of issues.

### 9. Sample Data

The project uses fictional issue records stored in sample_data.json.

### 10. Conclusion

Week 1 provides the basic Python issue-processing functionality for DevInsight AI Lite.