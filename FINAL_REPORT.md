# Customer Churn Prediction – Final Report

## 1. Problem Statement
The objective of this project is to predict whether a telecom customer is likely to leave the company (Churn) using machine learning techniques.

## 2. Dataset
- Dataset: Telco Customer Churn
- Target Variable: Churn
- Input Features: 24 features, including customer demographics, services, contract details, tenure and billing information.
- Data preprocessing and feature engineering were performed before model training.

## 3. Methodology
The following machine learning models were compared:
- Logistic Regression
- Random Forest
- XGBoost

XGBoost was selected as the final model based on its performance. The trained model was saved using Joblib and a prediction script (`predict_new.py`) was developed to predict churn for new customer CSV files.

## 4. Final Model Results

**Selected Model: XGBoost**

- ROC-AUC: 0.8468
- F1 Score: 0.6324
- Accuracy: 75%

**Confusion Matrix:**

| | Predicted Stay | Predicted Churn |
|---|---:|---:|
| Actual Stay | 758 | 277 |
| Actual Churn | 73 | 301 |

## 5. Limitations
- Model predictions depend on the quality and representativeness of the training dataset.
- Some customers may be incorrectly classified.
- Performance may change when applied to new customer populations.

## 6. Recommendations
- Identify customers with high churn probability.
- Offer targeted discounts and loyalty benefits.
- Improve customer support and service quality.
- Monitor model performance regularly and retrain when necessary.

## Conclusion
The XGBoost model achieved a ROC-AUC of 0.8468 and an F1 score of 0.6324. It can help identify customers at risk of leaving and support proactive customer retention strategies.
