
# Week 2 – Online Retail Exploratory Data Analysis

## 1. Project Objective
Analyze the cleaned Online Retail dataset to understand sales performance,
product performance, customer behavior, and monthly and country-wise trends.

## 2. Dataset Overview
- Total records: 49,716
- Unique products: 3,310
- Unique invoices: 14,190
- Identified customers: 3,775
- Countries: 38
- Date range: 2010-12-01 to 2011-12-09

## 3. Key Business KPIs
- Total net revenue: £970,157.61
- Total invoices: 14,190
- Average order value: £68.37
- Net units sold: 552,476

## 4. Product Analysis
- Top product by revenue: MEDIUM CERAMIC TOP STORAGE JAR
- Product revenue: £77,521.14
- Product quantity: 74,446

## 5. Country Analysis
- Highest revenue country: United Kingdom
- UK revenue: £830,017.93
- UK invoice count: 12,723

## 6. Monthly Sales Analysis
- Highest revenue month: 2011-01
- Highest monthly revenue: £136,156.66
- December 2011 is a partial month because the dataset ends on December 9.

## 7. Customer Analysis
- Identified customers: 3,775
- Repeat customers: 2,255
- One-time customers: 1,520
- Repeat customer rate: 59.74%

## 8. Important Data Observations
- The cleaned dataset contains no missing values or exact duplicate rows.
- There are 873 rows with negative quantities and negative amounts.
  These may represent returns or credit transactions.
- There are 12,374 rows with customer_id equal to 0.
  These records are excluded from identified-customer analysis.
- Customer 12346 has one unusually large transaction:
  74,215 units and £77,183.60 revenue. This should be investigated.
- December 2011 is incomplete and should not be compared directly
  with full months.

## 9. Business Insights
- The United Kingdom contributes the largest share of revenue.
- MEDIUM CERAMIC TOP STORAGE JAR is the highest-revenue product.
- January 2011 is the highest-revenue month.
- Repeat customers account for 59.74% of identified customers.
- Customer retention and product performance are useful areas
  for future business improvement.

## 10. Tools and Libraries
- Python
- Pandas
- Matplotlib
- Jupyter Notebook

## 11. Conclusion
The exploratory analysis identifies key sales trends, leading products,
important markets, and customer purchasing patterns. The findings can
support business decisions related to sales strategy, inventory planning,
and customer retention.

