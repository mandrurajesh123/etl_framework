def create_audit_table(
        spark,
        catalog,
        audit_schema):

    spark.sql(f"""

    CREATE TABLE IF NOT EXISTS {catalog}.{audit_schema}.etl_audit (
        batch_id STRING,
        table_name STRING,
        layer STRING,
        file_name STRING,
        records_read BIGINT,
        records_written BIGINT,
        status STRING,
        start_time TIMESTAMP,
        end_time TIMESTAMP,
        duration_seconds DOUBLE,
        archive_path STRING,
        error_message STRING
    )

    USING DELTA

    """)


def write_audit(
        spark,
        catalog,
        audit_schema,
        audit_record):

    from pyspark.sql.types import StructType, StructField, StringType, LongType, TimestampType, DoubleType

    # Ensure audit table exists
    create_audit_table(spark, catalog, audit_schema)

    # Define explicit schema for audit records (required for Spark Connect)
    audit_schema_type = StructType([
        StructField("batch_id", StringType(), True),
        StructField("table_name", StringType(), True),
        StructField("layer", StringType(), True),
        StructField("file_name", StringType(), True),
        StructField("records_read", LongType(), True),
        StructField("records_written", LongType(), True),
        StructField("status", StringType(), True),
        StructField("start_time", TimestampType(), True),
        StructField("end_time", TimestampType(), True),
        StructField("duration_seconds", DoubleType(), True),
        StructField("archive_path", StringType(), True),
        StructField("error_message", StringType(), True)
    ])

    # Create DataFrame with explicit schema
    audit_df = spark.createDataFrame([audit_record], schema=audit_schema_type)

    # Write to audit table
    audit_df.write.format("delta").mode("append").saveAsTable(
        f"{catalog}.{audit_schema}.etl_audit"
    )