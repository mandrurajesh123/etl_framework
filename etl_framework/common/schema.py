from pyspark.sql.types import *

customer_schema = StructType([

    StructField("customer_id", IntegerType()),

    StructField("customer_name", StringType()),

    StructField("city", StringType())

])


product_schema = StructType([

    StructField("product_id", StringType()),

    StructField("product_name", StringType()),

    StructField("category", StringType()),

    StructField("price", DoubleType())

])


orders_schema = StructType([

    StructField("order_id", StringType()),

    StructField("customer_id", IntegerType()),

    StructField("product_id", StringType()),

    StructField("quantity", IntegerType()),

    StructField("order_date", DateType())

])


schemas = {

    "customer": customer_schema,

    "product": product_schema,

    "orders": orders_schema

}