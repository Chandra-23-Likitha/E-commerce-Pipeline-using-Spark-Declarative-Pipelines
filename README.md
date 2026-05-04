# E-commerce-Pipeline-using-Spark-Declarative-Pipelines
📊 E-Commerce Pipeline using Spark (PySpark + SQL)
🚀 Project Overview

This project demonstrates an end-to-end ETL data pipeline built using PySpark, Spark SQL, and Databricks.

The pipeline processes e-commerce data from multiple source tables and transforms it through Bronze, Silver, and Gold layers, ensuring data quality and generating meaningful business insights.

🏗️ Architecture
1.Source Tables
   
2.Bronze Layer (Raw Data)
   
3.Silver Layer (Clean + Validated Data)
   
4.Gold Layer (Aggregated Insights)
📂 Tech Stack
Databricks (Community Edition)
PySpark
Spark SQL
Python
GitHub (Version Control)
📥 Source Data

Two main source tables:

1. Customers
--Customer_ID
--Name
--City
2. Orders
--Order_ID
--Customer_ID
--Order_Date
--Amount
🥉 Bronze Layer (Raw Data)
-Data is ingested from source tables without transformation
-Stored as raw tables:
-bronze_table_customers
-bronze_table_orders
🥈 Silver Layer (Clean + Validated Data)
🔹 Transformations:
   -Applied Data Quality (DQ) rules
   -Removed invalid records

✅ DQ Rules Applied:
   -Amount should not be NULL
   -Amount > 0
Customer fields should not be NULL
📌 Outputs:
--silver_customer_orders (valid data)
--quarantine_orders (invalid records)
--quarantine_customers (invalid records)
🥇 Gold Layer (Business Insights)
🔹 Gold Tables Created:
1. Gold Orders
--Total Orders
--Total sales
--Average Sales
--Average Order Value
2. Gold Customers
--Total Customer per id in a City

🧠 Key Features

✔ End-to-end ETL pipeline
✔ Multi-layer architecture (Bronze, Silver, Gold)
✔ Data Quality validation with quarantine tables
✔ PySpark 
✔ Aggregations for business insights





View output using:

display(gold_customers)
💬 Sample Business Insights
average amount per order
Total customers for each city
Average order value
