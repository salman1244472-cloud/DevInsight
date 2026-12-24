import json
from pathlib import Path
from .issue import Issue
from .issue_manager import IssueManager


def load_issues(manager):
    try:
       
        data_file = Path(__file__).parent / "sample_data.json"

        with open(data_file, "r", encoding="utf-8") as file:
            data = json.load(file)

        for item in data:
            issue = Issue(
                item["issue_id"],
                item["title"],
                item["priority"],
                item["status"]
            )
            manager.add_issue(issue)

        print("Sample data loaded successfully.")

    except FileNotFoundError:
        print("Sample data file not found.")

    except json.JSONDecodeError:
        print("Invalid JSON file.")

    except (KeyError, ValueError) as error:
        print("Data error:", error)


def main():
    manager = IssueManager()

    load_issues(manager)

    while True:
        print("\n===== DevInsight AI Lite =====")
        print("1. Display all issues")
        print("2. Search issues")
        print("3. Sort issues by priority")
        print("4. Show summary")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            manager.display_issues()

        elif choice == "2":
            keyword = input("Enter search keyword: ")
            results = manager.search_issue(keyword)

            if results:
                for issue in results:
                    print(issue.to_dict())
            else:
                print("No matching issues found.")

        elif choice == "3":
            sorted_issues = manager.sort_issues()

            for issue in sorted_issues:
                print(issue.to_dict())

        elif choice == "4":
            summary = manager.generate_summary()

            print("\n===== Issues Summary =====")
            for key, value in summary.items():
                print(f"{key}: {value}")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()