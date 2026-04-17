import dlt
from pyspark.sql.functions import *
@dlt.table(
    name="gold_customers"
)
def gold_customers():
    df=spark.readStream.table("silver_transform_customers")
    transformers_gold_customers=df.groupBy("City").agg(count("Customer_ID").alias("total_customers"))
    return transformers_gold_customers
@dlt.table(
    name="golde_orders"
)
def gold_orders():
    df=spark.readStream.table("silver_transform_orders")
    transformers_gold_orders=df.groupBy("order_id").agg(count("Order_ID").alias("total_orders"),sum("amount").alias("total_sales"),avg("amount").alias("avg_sales"))
    return transformers_gold_orders