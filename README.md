# DevInsight AI Lite

## Week 1 - Python Issue Processing Utility

## Student Information

- Student Name: Salman Mohammad Abu Mmousa
- GitHub Username: salman1244472-cloud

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
- Object-Oriented Programming (OOP)
- Python unittest

### 3. Project Structure

```text
DevInsight/
│
├── week1/
│   ├── __init__.py
│   ├── main.py
│   ├── issue.py
│   ├── issue_manager.py
│   ├── sample_data.json
│   └── test_issue.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

### 4. Setup Instructions

1. Install Python 3.
2. Clone or download the project.
3. Open the project folder in VS Code.
4. Create a virtual environment:

```bash
python -m venv venv
```

5. Activate the virtual environment.

### 5. How to Run

Run the application from the project root directory:

```bash
python -m week1.main
```

### 6. How to Run Tests

Run the unit tests using:

```bash
python -m unittest week1.test_issue -v
```

### 7. Testing

The project includes eight unit tests:

- Empty issue ID.
- Empty issue title.
- Invalid priority.
- Invalid status.
- Duplicate issue ID.
- Title containing only spaces.
- Searching with no results.
- Empty issue summary.

### 8. Big-O Complexity

- Searching issues: O(n)
- Sorting issues: O(n log n)
- Generating summary: O(n)

Where n represents the number of issues.

### 9. Sample Data

The project uses fictional issue records stored in sample_data.json.

### 10. GitHub Repository

Repository URL:

https://github.com/salman1244472-cloud/DevInsight

### 11. Conclusion

Week 1 provides the basic Python issue-processing functionality for DevInsight AI Lite.


## 12. Individual Contribution

This project was completed individually.

1. Project development and implementation.
2. Testing and debugging.
3. Documentation and README preparation.
4. GitHub repository management.

## Week 2 - Requirements and System Design

Week 2 documentation includes:

- Software Requirements Specification (SRS).
- Product Backlog and Acceptance Criteria.
- Use Case Diagram.
- Entity Relationship Diagram (ERD).
- System Architecture Diagram.
- Requirements Traceability Matrix.

[View Week 2 Documentation](week2/)

## GitHub Project Board

[View DevInsight AI Lite Development Board](https://github.com/users/salman1244472-cloud/projects/1)

[GitHub Repository](https://github.com/salman1244472-cloud/DevInsight)

## Week 3 - Backend API Development

### 1. Project Description

Week 3 focuses on developing the backend API for DevInsight AI Lite.

The system uses FastAPI and SQLAlchemy to manage issues and store data in a relational database.

### 2. Technologies Used

- Python 3
- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic
- SQLite

### 3. Database

The project uses SQLite as its local relational database.

The database includes the following entities:

- User
- Category
- Issue

### 4. API Features

The API supports the following operations:

- Create a new issue.
- View all issues.
- View a specific issue by ID.
- Update an existing issue.
- Delete an issue.
- Validate user and category relationships.
- Validate issue data and handle errors.

### 5. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /issues/ | Create an issue |
| GET | /issues/ | Get all issues |
| GET | /issues/{issue_id} | Get an issue by ID |
| PUT | /issues/{issue_id} | Update an issue |
| DELETE | /issues/{issue_id} | Delete an issue |

### 6. Setup Instructions

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### 7. Database Initialization

The SQLite database is initialized automatically when the application starts.

The application creates the required tables using SQLAlchemy.

A default demo user is also created:

- User ID: 1
- Username: Demo User
- Email: demo@devinsight.local

The database file is stored locally as `devinsight.db`.

### 8. How to Run the API

Run the following command from the project root directory:

```bash
python -m uvicorn week3.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

### 9. API Documentation

Interactive API documentation is available through Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Swagger UI allows users to test all available API endpoints.

### 10. Sample API Requests

**Create an Issue (POST /issues/)**

```json
{
  "user_id": 1,
  "title": "Login page error",
  "description": "Users cannot log in",
  "priority": "High",
  "status": "Open",
  "category_id": null
}
```

**Update an Issue (PUT /issues/{issue_id})**

```json
{
  "status": "Closed"
}
```

### 11. Validation and Error Handling

The API validates incoming data using Pydantic.

Examples of handled responses:

- 200: Successful request.
- 400: Invalid user or category relationship.
- 404: Issue not found.
- 422: Request validation error.
- 500: Internal database error.

### 12. Week 3 Source Code

[View Week 3 Backend Source Code](week3/)

### 13. Individual Contribution

The Week 3 backend was implemented individually, including:

1. Database models and relationships.
2. FastAPI endpoint development.
3. Pydantic request validation.
4. CRUD operations.
5. API testing and debugging.
6. Documentation and GitHub updates.

---

14. Week 4 - Full-Stack Web Application

The Week 4 implementation connects the frontend interface with the existing FastAPI backend and SQLite database.

Implemented Features:

1. Responsive web interface using HTML, CSS, and Bootstrap.
2. Shared page layout using Jinja2 templates.
3. Issue creation through a web form.
4. Issue editing and status updates.
5. Issue search and status filtering.
6. Server-side input validation and error handling.
7. Success and error messages for user feedback.
8. JavaScript integration.

Project Structure:

- "week4/main.py" - Web application routes.
- "week4/templates/" - HTML templates.
- "week4/static/css/style.css" - Custom styling.
- "week4/static/js/app.js" - JavaScript functionality.

Evidence Screenshots:

- "home_page.png"
- "issues_list.png"
- "create_issue.png"

How to Run Week 4:

1. Install the required dependencies:

pip install -r requirements.txt

2. Run the application:

python -m uvicorn week4.main:app --reload --port 8001

3. Open the application in your browser:

http://127.0.0.1:8001

GitHub: "Week 4 - Full-Stack Web Application" (week4/)


Individual Contribution:

The Week 4 frontend and backend integration were implemented individually, including page development, form handling, issue management, search, filtering, validation, and testing. 

---

### 15. Week 5 - Applied Machine Learning

**Objective:**
Train a machine learning model to automatically predict software issue categories from issue descriptions.

**Dataset:**
- 80 fictional issue reports.
- 5 categories: Authentication, Database, UI_UX, Performance, and API.
- 16 reports per category.
- No missing or duplicate records.

**Machine Learning Approach:**
- TF-IDF for text feature extraction.
- Logistic Regression classifier.
- Majority-Class Baseline for comparison.
- Stratified 80/20 train-test split.
- Random state: 42.

**Evaluation Results:**

| Metric | Baseline | Trained Model |
|---|---:|---:|
| Accuracy | 18.75% | 87.50% |
| Precision | 3.75% | 92.00% |
| Recall | 20.00% | 90.00% |
| F1-score | 6.32% | 88.33% |

**Files:**
- `week5/issues_dataset.csv`
- `week5/label_rules.md`
- `week5/inspect_data.py`
- `week5/train_model.py`
- `week5/model_evaluation.md`
- `week5/issue_classifier.joblib`

**Run Instructions:**

```bash
python -m pip install -r requirements.txt
python week5/inspect_data.py
python week5/train_model.py
```

**Individual Contribution:**

Prepared the fictional dataset, implemented data inspection, developed the TF-IDF and Logistic Regression pipeline, compared it with a baseline classifier, evaluated the results, analyzed classification errors, and saved the trained model.