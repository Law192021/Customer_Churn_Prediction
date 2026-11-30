# Customer Churn Prediction

## Project Overview
Customer Churn Prediction is a Machine Learning project that predicts whether a customer is likely to leave a telecom service.

The project uses customer information, service usage, contract details, and billing information to identify potential churn customers.

## Objectives
- Perform Exploratory Data Analysis (EDA).
- Perform Feature Engineering.
- Build Machine Learning classification models.
- Handle imbalanced customer data.
- Tune hyperparameters using RandomizedSearchCV.
- Compare models using ROC-AUC and F1 Score.
- Select a business-based classification threshold.
- Identify important features influencing churn predictions.

## Dataset
Telco Customer Churn Dataset.

- Total Records: 7,043
- Features: 21 original columns
- Target Variable: Churn
- Classes: Yes / No

## Machine Learning Models
1. Dummy Classifier
2. Logistic Regression
3. Random Forest Classifier
4. XGBoost Classifier

## Hyperparameter Tuning
RandomizedSearchCV was used to tune the best two models.

Scoring Metric: ROC-AUC

Cross Validation: 3-Fold

Best Cross-Validation ROC-AUC:
- XGBoost: 0.849183
- Logistic Regression: 0.846195

## Model Evaluation
Models are evaluated using:
- ROC-AUC
- F1 Score
- Precision
- Recall

## Business Threshold Selection
A classification threshold was selected with the business objective of identifying at least 75% of customers likely to churn.

This helps the business identify potential churn customers and plan customer retention strategies.

## Feature Importance
Feature importance analysis is performed to identify the top five features contributing to churn predictions.

## Project Structure
```text
Customer_Churn_Prediction/
│
├── data/
├── notebooks/
│   ├── churn_eda.ipynb
│   ├── feature_baseline_models.ipynb
│   └── xgboost_tuning_comparison.ipynb
│
├── results/
│   ├── final_model_comparison.csv
│   ├── roc_curve_comparison.png
│   ├── feature_importance.png
│   ├── feature_importance.csv
│   ├── threshold_analysis.csv
│   └── top_5_features.csv
│
└── README.md
```

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Matplotlib
- Seaborn
- Jupyter Notebook

## Installation

```bash
pip install pandas numpy scikit-learn xgboost matplotlib seaborn jupyter
```

## Author
Lawrancekirubakaran R

## Model Performance Visualizations

### ROC Curve Comparison

The ROC curve compares the classification performance of Logistic Regression, Random Forest, and XGBoost models.

![ROC Curve Comparison](results/roc_curve_comparison.png)

### Feature Importance

The feature importance chart highlights the most influential features used by the best-performing model to predict customer churn.

![Feature Importance](results/feature_importance.png)

## Results

The tuned XGBoost model achieved a cross-validation ROC-AUC of 0.849183.

The business threshold was selected to target at least 75% churn recall, helping identify customers who may leave the service.