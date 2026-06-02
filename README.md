# Retail Sales Data Engineering & Business Insights Project

## Project Overview

This project was developed as part of a Data Engineering use case assignment focused on building an end-to-end retail sales analytics pipeline.

The solution processes raw retail transaction datasets, performs data cleaning and transformation, applies PII masking, validates business rules, generates KPIs, and builds an interactive Power BI dashboard for business intelligence reporting.

---

# Business Problem

The retail datasets contained multiple real-world data quality issues including:

- Missing values
- Duplicate transaction records
- Inconsistent product names
- Inconsistent category formats
- Invalid quantities
- Mixed date formats
- Sensitive customer information exposure

These issues impacted reporting accuracy and business decision-making.

The objective was to create a reliable analytics-ready retail dataset and generate meaningful business insights.

---

# Tools & Technologies Used

- Python
- Pandas
- NumPy
- Jupyter Notebook
- Power BI Desktop
- Git & GitHub
- VS Code

---

# Project Workflow

Raw Excel Files  
↓  
Data Ingestion  
↓  
Data Cleaning & Standardization  
↓  
PII Masking  
↓  
Data Transformation  
↓  
Validation & Quality Checks  
↓  
Curated Dataset Generation  
↓  
Power BI Dashboard Development  
↓  
Business Insights Generation

---

# Data Engineering Tasks Performed

## Data Cleaning
- Standardized column names
- Fixed inconsistent categories
- Standardized product names
- Converted mixed date formats
- Handled missing prices using master dataset
- Removed invalid quantity records
- Removed failed transactions
- Resolved duplicate transaction issues

## PII Masking
- Masked email addresses
- Masked phone numbers
- Removed raw sensitive data fields

## Data Transformation
- Merged retail datasets
- Created revenue metrics
- Generated KPI columns
- Created month/year analytical fields

## Validation Checks
- Null validation
- Duplicate validation
- Revenue validation
- Business-rule validation
- Datatype validation

---

# KPIs Generated

- Total Revenue
- Gross Revenue
- Discount Amount
- Revenue by Category
- Revenue by City
- Best Selling Products
- Monthly Revenue Trends
- Average Transaction Value
- Payment Method Analysis
- Customer Revenue Analysis

---

# Power BI Dashboard Features

- KPI Cards
- Revenue Analysis Charts
- Product Performance Analysis
- Monthly Trend Analysis
- Interactive Slicers
- Customer Insights
- Payment Method Insights

---

# Key Business Insights

- Electronics generated the highest overall revenue contribution.
- Laptop was identified as the highest revenue-generating product.
- Dining Table recorded the highest quantity sold.
- Chennai generated the highest city-wise revenue.
- August recorded the highest monthly revenue.
- Electronics products received the highest average discounts.

---

# Project Structure

```text
Retail-Sales-Project/
│
├── Code/
├── Dataset/
├── Output/
├── PowerBI/
├── Screenshots/
├── Documentation/
│   ├── Architecture/
│   └── Business_Insights/
│
├── README.md
```

---

# Dashboard Preview

![Dashboard](Screenshots/dashboard_main.png)

---

# Future Improvements

- Azure Data Factory integration
- SQL database integration
- Automated ETL scheduling
- Cloud deployment
- Real-time streaming pipeline

---

# Conclusion

This project successfully demonstrates an end-to-end retail data engineering and business intelligence workflow including ingestion, cleaning, transformation, validation, governance, KPI generation, and dashboard reporting.