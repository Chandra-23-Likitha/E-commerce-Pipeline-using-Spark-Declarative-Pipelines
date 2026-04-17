import dlt
from pyspark.sql.functions import *
dqx_rules_customers={
    "rule1":"Customer_ID IS NOT NULL",
    "rule2":"Name IS NOT NULL",
    "rule3":"City IS NOT NULL"
}
#creating silver transform table
@dlt.table(
    name="silver_transform_customers"
)
@dlt.expect_all_or_drop(dqx_rules_customers)
def silver_transform_customers():
    df=spark.readStream.table("bronze_table_customers")
    transformed_df_customers=df.withColumn("City",initcap(col("City"))).withColumn("Name",initcap(col("Name")))
    return transformed_df_customers

dqx_rules_orders={
    "rule1":"order_id IS NOT NULL",
    "rule2":"order_date IS NOT NULL",
    "rule3":"amount IS NOT NULL AND amount>0"
}
@dlt.table(
    name="silver_transform_orders"
)
@dlt.expect_all_or_drop(dqx_rules_orders)
def silver_transform_orders():
    df=spark.readStream.table("bronze_table_orders")
    transformed_df_orders=df.withColumn("order_date",to_date(col("order_date"),"MM-dd-yyyy")).withColumn("amount",when(col("amount")>500,"expensive").otherwise("affordable"))
    return transformed_df_orders


   

    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
