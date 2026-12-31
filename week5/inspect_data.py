import pandas as pd

# Load dataset
data = pd.read_csv("week5/issues_dataset.csv")

# Display first rows
print("First 5 Issues:")
print(data.head())

# Dataset information
print("\nDataset Information:")
print("Total Issues:", len(data))
print("Missing Values:")
print(data.isnull().sum())

# Count issues in each category
print("\nCategory Distribution:")
print(data["category"].value_counts())

# Check duplicate reports
print("\nDuplicate Issues:")
print(data.duplicated(subset=["issue_text"]).sum())