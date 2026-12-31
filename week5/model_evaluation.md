# Week 5 - Model Evaluation

## 1. Dataset Information

- Dataset Name: DevInsight Issue Dataset
- Total Records: 80
- Number of Categories: 5
- Records per Category: 16
- Missing Values: 0
- Duplicate Issues: 0

## 2. Dataset Source

The dataset was manually created using fictional issue reports for educational and training purposes.

No real user information or private data was used.

## 3. Data Categories

The dataset contains five categories:

- Authentication
- Database
- UI_UX
- Performance
- API

## 4. Data Splitting

The dataset was divided into:

- Training Data: 80% (64 records)
- Testing Data: 20% (16 records)
- Random State: 42
- Stratified Split: Yes

## 5. Machine Learning Pipeline

The model uses:

- TF-IDF Vectorizer for text feature extraction.
- Logistic Regression for issue classification.
- Scikit-learn Pipeline to combine preprocessing and classification.

## 6. Baseline Comparison

A Majority-Class Baseline was used for comparison.

| Metric | Baseline | Trained Model |
|---|---:|---:|
| Accuracy | 18.75% | 87.50% |
| Precision | 3.75% | 92.00% |
| Recall | 20.00% | 90.00% |
| F1-score | 6.32% | 88.33% |

## 7. Classification Results

The trained model achieved:

- Accuracy: 87.50%
- Macro Precision: 92.00%
- Macro Recall: 90.00%
- Macro F1-score: 88.33%

## 8. Error Analysis

The model incorrectly classified two Performance issues as Database issues:

1. Searching through records is very slow.
2. Search results appear very slowly.

This may be because search-related terms can appear in both database and performance issues.

## 9. Limitations

- The dataset contains only 80 fictional reports.
- The test set contains only 16 records.
- Some issue descriptions may share similar words across categories.
- More real-world examples would be needed to evaluate generalization reliably.

## 10. Reproduction Instructions

Run the following commands from the project root directory:

```bash
python -m pip install -r requirements.txt
python week5/inspect_data.py
python week5/train_model.py
```

The trained model is saved as:

`week5/issue_classifier.joblib`

## 11. Conclusion

The TF-IDF and Logistic Regression model achieved 87.50% accuracy, outperforming the Majority-Class Baseline.

The results demonstrate that text classification can help automatically categorize software issue reports.