# DevInsight AI Lite
## Software Requirements Specification (SRS)

### 1. Introduction

#### 1.1 Purpose
The purpose of this document is to describe the requirements of DevInsight AI Lite, an issue management and classification system.

#### 1.2 Project Scope
DevInsight AI Lite is a web-based system designed to help users manage software issues, classify them by category, and identify possible duplicate issues.

The system allows users to create, view, update, search, and manage issues.

#### 1.3 Intended Audience
- Students and developers.
- Project administrators.
- Software engineering teams.

### 2. Overall Description

#### 2.1 Product Perspective
DevInsight AI Lite is a standalone web application consisting of a frontend interface, a backend API, a relational database, and a machine learning component.

#### 2.2 Product Functions
- Create and manage software issues.
- Search and filter issues.
- Classify issues automatically.
- Suggest possible duplicate issues.
- Display issue information and status.
#### 2.3 User Roles

##### Reporter
- Creates new software issues.
- Views submitted issues.
- Searches for existing issues.

##### Reviewer
- Reviews reported issues.
- Updates issue information.
- Changes issue status.
- Reviews classification and duplicate suggestions.

#### 2.4 Main System Workflow

1. The Reporter opens the web application.
2. The Reporter enters the issue title and description.
3. The system validates the submitted information.
4. The system saves the valid issue in the database.
5. The Machine Learning Model predicts the issue category.
6. The Duplicate Detection Module searches for similar issues.
7. The system displays the classification result and possible duplicates.
8. The Reviewer examines the issue and updates its status.
9. The issue is tracked until it is resolved.

##### Unsuccessful Workflows

- If required information is missing, the system displays a validation error.
- If the issue cannot be saved, the system displays an error message.
- If no similar issue is found, the system displays a message indicating that no duplicates were detected.
- If an issue does not exist, the system informs the user that it cannot be found.

### 3. Functional Requirements

#### FR-01: Create Issue
The system shall allow Reporters to create new software issues.

#### FR-02: View Issues
The system shall allow users to view all recorded issues.

#### FR-03: Update Issues
The system shall allow Reviewers to update existing issue information.

#### FR-04: Manage Issue Status
The system shall allow Reviewers to change issue status.

#### FR-05: Search Issues
The system shall allow users to search for issues.

#### FR-06: Filter Issues
The system shall allow users to filter issues by category, priority, or status.

#### FR-07: Automatic Classification
The system shall classify issues using a machine learning model.

#### FR-08: Duplicate Suggestions
The system shall identify and suggest potentially duplicate issues.

### 4. Non-Functional Requirements

#### NFR-01: Performance
The system shall respond to standard issue-management API requests within 2 seconds under normal test conditions.

#### NFR-02: Security
The system shall validate user input and protect sensitive information.

#### NFR-03: Usability
The system interface should be simple and easy to use.

#### NFR-04: Reliability
The system should handle invalid input without crashing.

#### NFR-05: Maintainability
The system code should be organized into modules to support future updates.

#### NFR-06: Compatibility
The web application should work on modern web browsers.

### 5. User Stories and Acceptance Criteria

#### US-01: Create an Issue
As a user, I want to create a new issue so that I can report a software problem.

Acceptance Criteria:
- The user can enter an issue title and description.
- The system validates the required fields.
- The system saves the issue when the input is valid.
- The system displays an error message when required information is missing.

#### US-02: View Issues
As a user, I want to view recorded issues so that I can track reported problems.

Acceptance Criteria:
- The system displays the available issues.
- Each issue displays its title, priority, category, and status.

#### US-03: Update an Issue
As a user, I want to update an issue so that I can correct or modify its information.

Acceptance Criteria:
- The user can select an existing issue.
- The user can modify its information.
- The system saves valid changes.

#### US-04: Search Issues
As a user, I want to search for issues so that I can find a specific problem.

Acceptance Criteria:
- The user can search using keywords.
- The system displays matching issues.
- The system displays a message when no results are found.

#### US-05: Classify Issues
As a user, I want the system to classify issues automatically so that I can organize reported problems.

Acceptance Criteria:
- The system processes the issue description.
- The machine learning model predicts an issue category.
- The system displays the predicted category.

#### US-06: Find Duplicate Issues
As a user, I want to receive duplicate issue suggestions so that I can avoid reporting the same problem multiple times.

Acceptance Criteria:
- The system compares a new issue with existing issues.
- The system displays possible duplicate suggestions.
- The user can review the suggestions.

#### US-07: Filter Issues

As a user, I want to filter issues by category, priority, or status so that I can find relevant issues easily.

Acceptance Criteria:
- The user can select a category, priority, or status filter.
- The system displays issues matching the selected filters.
- The system displays a message when no issues match the selected filters.

#### US-08: Change Issue Status

As a Reviewer, I want to change an issue status so that I can track its progress.

Acceptance Criteria:
- The Reviewer can select an existing issue.
- The Reviewer can change its status.
- The system saves and displays the updated status.

### User Stories and Functional Requirements Mapping

| User Story | Functional Requirement |
|---|---|
| US-01 | FR-01 |
| US-02 | FR-02 |
| US-03 | FR-03 |
| US-04 | FR-05 |
| US-05 | FR-07 |
| US-06 | FR-08 |
| US-07 | FR-06 |
| US-08 | FR-04 |

### 6. Measurable Non-Functional Requirements

#### NFR-07: Response Time
The system should display normal issue search results within 2 seconds when processing up to 1,000 stored issues in the test environment.

#### NFR-08: Classification Time
The system should return an issue classification result within 3 seconds under normal test conditions.

#### NFR-09: Input Validation
The system shall reject submissions with missing required fields and display a clear validation message.

#### NFR-10: Error Handling
The system shall return an appropriate error response for invalid requests without crashing the application.

#### NFR-11: Data Integrity
The system shall preserve saved issue information when users view or search for issues.

#### NFR-12: Browser Compatibility
The web application shall be tested on the latest stable versions of Google Chrome and Microsoft Edge.