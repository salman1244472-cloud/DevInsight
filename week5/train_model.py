import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# Load dataset
data = pd.read_csv("week5/issues_dataset.csv")

X = data["issue_text"]
y = data["category"]

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Majority-class baseline
baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(X_train, y_train)
baseline_predictions = baseline.predict(X_test)

# TF-IDF and Logistic Regression pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train model
model.fit(X_train, y_train)
predictions = model.predict(X_test)

# Evaluation function
def evaluate_model(name, actual, predicted):
    print(f"\n{name}")
    print("-" * 40)

    print("Accuracy:", accuracy_score(actual, predicted))
    print(
        "Precision:",
        precision_score(actual, predicted, average="macro", zero_division=0)
    )
    print(
        "Recall:",
        recall_score(actual, predicted, average="macro", zero_division=0)
    )
    print(
        "F1-score:",
        f1_score(actual, predicted, average="macro", zero_division=0)
    )

# Evaluate baseline and trained model
evaluate_model("Majority-Class Baseline", y_test, baseline_predictions)
evaluate_model("TF-IDF + Logistic Regression", y_test, predictions)

# Detailed classification report
print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

# Confusion matrix
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# Show incorrect predictions
print("\nMisclassified Issues:")

for text, actual, predicted in zip(X_test, y_test, predictions):
    if actual != predicted:
        print("Issue:", text)
        print("Actual:", actual)
        print("Predicted:", predicted)
        print("-" * 30)

# Save trained model
joblib.dump(model, "week5/issue_classifier.joblib")

print("\nModel saved successfully!")
  