```mermaid
flowchart LR
    Reporter([Reporter])
    Reviewer([Reviewer])

    subgraph System["DevInsight AI Lite"]
        UC1((Create Issue))
        UC2((View Issues))
        UC3((Search Issues))
        UC4((Filter Issues))
        UC5((View Classification))
        UC6((View Duplicate Suggestions))
        UC7((Update Issue))
        UC8((Change Issue Status))
    end

    Reporter --> UC1
    Reporter --> UC2
    Reporter --> UC3
    Reporter --> UC4

    Reviewer --> UC2
    Reviewer --> UC5
    Reviewer --> UC6
    Reviewer --> UC7
    Reviewer --> UC8
    ```