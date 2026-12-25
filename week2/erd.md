```mermaid
erDiagram
    USER ||--o{ ISSUE : creates
    CATEGORY ||--o{ ISSUE : classifies
    ISSUE ||--o{ DUPLICATE_SUGGESTION : source
    ISSUE ||--o{ DUPLICATE_SUGGESTION : suggested

    USER {
        int user_id PK
        string username
        string email
    }

    CATEGORY {
        int category_id PK
        string category_name
    }

    ISSUE {
        int issue_id PK
        int user_id FK
        int category_id FK
        string title
        string description
        string priority
        string status
        datetime created_at
    }

    DUPLICATE_SUGGESTION {
        int suggestion_id PK
        int issue_id FK
        int suggested_issue_id FK
        float similarity_score
    }
    ```