```mermaid
flowchart LR
    subgraph Browser["Browser"]
        User([User])
        UI["Web Interface"]
    end

    subgraph Backend["Backend - FastAPI"]
        API["API Endpoints"]
        IM["Issue Management"]
        V["Input Validation"]
    end

    subgraph Database["Database"]
        DB[("Relational Database")]
    end

    subgraph AI["AI Components"]
        ML["ML Classification Model"]
        DD["Duplicate Detection"]
    end

    User --> UI
    UI -->|"HTTP Request"| API
    API --> V
    V --> IM
    IM <-->|"Save and Retrieve Issues"| DB
    IM --> ML
    ML -->|"Predicted Category"| IM
    IM --> DD
    DD -->|"Similar Issues"| IM
    IM --> API
    API -->|"Response"| UI
    ```