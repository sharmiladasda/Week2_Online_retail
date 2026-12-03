# Week 2 – Online Retail Data Analysis and Sales Prediction

## 1. Project Overview

This project focuses on cleaning, exploring, analyzing, and predicting sales using an Online Retail dataset.

The main objective is to understand business performance, identify sales trends, analyze customer purchasing behaviour, and build a machine learning model to predict daily sales revenue.

## 2. Dataset Description

- **Dataset:** Online Retail Dataset
- **Original file:** `online_retail.csv`
- **Cleaned file:** `online_retail_cleaned.csv`
- **Original dataset:** 50,000? 
- **Cleaned dataset:** 49,716 rows
- **Columns:** 9

The dataset contains transaction information such as invoice number, product description, quantity, invoice date, unit price, customer ID, country, and total amount.

## 3. Tools and Technologies Used

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Microsoft Excel

## 4. Project Tasks

### Task 1: Data Cleaning

Activities performed:
- Inspected the raw dataset.
- Identified and handled missing values.
- Checked duplicate records.
- Validated data types and values.
- Cleaned and prepared the dataset.
- Saved the cleaned dataset separately.

**Output:** `Data/Cleaned/online_retail_cleaned.csv`

**Report:** `reports/Task1_Data_Cleaning_Report.docx`

### Task 2: Exploratory Data Analysis (EDA)

Activities performed:
- Analyzed overall sales and revenue.
- Calculated important business KPIs.
- Identified top-selling products.
- Analyzed country-wise revenue.
- Studied monthly sales trends.
- Analyzed customer purchasing behaviour.
- Created visualizations to understand business performance.

Key findings:
- Net Revenue: £970,157.61
- Total Invoices: 14,190
- Average Order Value: £68.37
- Net Units Sold: 552,476
- Top Country by Revenue: United Kingdom
- Repeat Customer Rate: 59.74%

**Notebook:** `Notebooks/Task2_Exploratory_Data_Analysis.ipynb`

**Report:** `reports/Week2_EDA_Report.md`

### Task 3: Sales Prediction Model

Activities performed:
- Aggregated transaction data into daily revenue.
- Created date-based features.
- Split the dataset chronologically into training and testing sets.
- Built a Linear Regression model.
- Built a Random Forest Regression model.
- Evaluated both models using MAE, MSE, RMSE, and R².
- Compared model performance.
- Visualized actual versus predicted sales.
- Analyzed feature importance.

Model comparison:
- Linear Regression MAE: £2,106.88
- Random Forest MAE: £1,528.87
- Selected Model: Random Forest Regressor

The Random Forest model performed better than Linear Regression on the evaluation metrics. However, its R² score was approximately 0.01, indicating that its predictive performance remains weak and could be improved.

**Notebook:** `Notebooks/Task3_Sales_Prediction_Model.ipynb`

**Report:** `reports/Task3_Sales_Prediction_Report.md`

## 5. Project Folder Structure

```text
Week2_Online_retail/
│
├── Data/
│   ├── Raw/
│   │   └── online_retail.csv
│   └── Cleaned/
│       └── online_retail_cleaned.csv
│
├── Notebooks/
│   ├── Task2_Exploratory_Data_Analysis.ipynb
│   └── Task3_Sales_Prediction_Model.ipynb
│
├── Scripts/
│   ├── data_cleaning.py
│   ├── data_inspection.py
│   └── data_visualization.py
│
├── outputs/
│   ├── charts/
│   ├── dashboard/
│   ├── random_forest_sales_predictions.csv
│   ├── model_performance_comparison.csv
│   └── random_forest_feature_importance.csv
│
├── reports/
│   ├── Task1_Data_Cleaning_Report.docx
│   ├── Week2_EDA_Report.md
│   └── Task3_Sales_Prediction_Report.md
│
└── README.md
```

## 6. How to Run the Project

1. Download or open the project folder.
2. Install the required Python libraries:

   `pip install pandas numpy matplotlib seaborn scikit-learn openpyxl`

3. Open Jupyter Notebook.
4. Navigate to the `Notebooks` folder.
5. Open the Task 2 or Task 3 notebook.
6. Ensure the cleaned dataset is available in `Data/Cleaned/`.
7. Run the notebook cells in sequence.

## 7. Conclusion

This project provided practical experience in data cleaning, exploratory data analysis, business KPI calculation, data visualization, and machine learning.

The analysis identified important sales patterns, leading products, customer behaviour, and geographical revenue distribution. The prediction task compared Linear Regression and Random Forest models, with Random Forest achieving better results, although further improvements are needed.

## 8. Author Details

**Author:** [Sharmila Das ]
  
**Project:** Week 2 – Online Retail Data Analysis and Sales Prediction  
**Tools:** Python, Jupyter Notebook, Pandas, Matplotlib, Seaborn, Scikit-learn
