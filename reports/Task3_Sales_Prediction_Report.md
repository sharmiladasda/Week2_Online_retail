
# Task 3: Sales Prediction Model

## 1. Objective
The objective of this task is to build machine learning
models to predict daily revenue using historical Online
Retail sales data.

## 2. Dataset Overview
- Dataset: Cleaned Online Retail Dataset
- Total daily records: 374
- Start date: 2010-12-01
- End date: 2011-12-09
- Target variable: Daily Revenue (£)

## 3. Data Preparation
- Converted transaction dates into datetime format.
- Aggregated transaction revenue into daily revenue.
- Created calendar-based features.
- Split the data chronologically into 80% training
  and 20% testing data.

Training records: 299
Testing records: 75

## 4. Models Used
1. Linear Regression
2. Random Forest Regressor

## 5. Model Performance

| Metric | Linear Regression | Random Forest |
|---|---:|---:|
| MAE | £2,106.88 | £1,528.87 |
| MSE | 7,761,225.83 | 6,278,630.84 |
| RMSE | £2,785.90 | £2,505.72 |
| R2 Score | -0.2226 | 0.0110 |

## 6. Feature Importance
     Feature  Importance
 day_of_year    0.386409
         day    0.300876
 day_of_week    0.206083
week_of_year    0.097238
       month    0.008313
        year    0.001081

## 7. Key Findings
- Random Forest achieved a lower MAE and RMSE
  than Linear Regression.
- Random Forest was the better model among the
  two models tested.
- Day of year was the most important feature.
- Day of month and day of week were also influential.
- The Random Forest R2 score was 0.0110,
  indicating that the model explains very little
  variation in daily revenue.

## 8. Limitations
- The dataset covers approximately one year.
- Calendar features alone may not capture sales patterns.
- Returns and unusually large transactions can affect
  daily revenue.
- The model requires further improvement before
  being used for reliable business forecasting.

## 9. Conclusion
Two machine learning models were developed and
evaluated for daily revenue prediction.

Random Forest performed better than Linear Regression
based on the evaluation metrics. However, its low R2
score indicates that prediction accuracy remains limited.

Further improvements could include lagged sales features,
rolling averages, holiday information, and additional
historical data.

## 10. Output Files
- random_forest_sales_predictions.csv
- model_performance_comparison.csv
- random_forest_feature_importance.csv
