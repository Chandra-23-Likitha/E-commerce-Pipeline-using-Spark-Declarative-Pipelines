import dlt
#creating bronze tables for customer_analysis
@dlt.table(
    name="bronze_table_customers"
)
def bronze_table_customers():
    df=spark.readStream.table("workspace.default.customer_analysis")
    return df


#creating bronze tables for orders_source
@dlt.table(
    name="bronze_table_orders"
)
def bronze_table_orders():
    df=spark.readStream.table("workspace.default.orders_source")
    return df