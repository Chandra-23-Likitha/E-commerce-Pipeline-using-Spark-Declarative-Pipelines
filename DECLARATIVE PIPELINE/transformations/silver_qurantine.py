import dlt
from pyspark.sql.functions import *
@dlt.table(
    name="silver_qurantine_customers"
)
def silver_qurantine_customers():
  
    df=spark.readStream.table("bronze_table_customers")
    invalid_condition="Customer_ID IS NULL OR City IS NULL OR NAME IS NULL"
    transformed_silver_quarantine=df.filter(invalid_condition)
    return transformed_silver_quarantine
@dlt.table(
    name="silver_quarntine_orders"
)
def silver_qurantine_orders():
    df=spark.readStream.table("bronze_table_orders")
    invalid_condition="Order_ID IS NULL OR Customer_ID IS NULL OR Order_Date IS NULL OR amount IS NULL"
    transformed_silver_quarantine_orders=df.filter(invalid_condition)
    return transformed_silver_quarantine_orders