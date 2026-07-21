def initialize_environment(
        spark,
        catalog,
        bronze_schema,
        silver_schema,
        gold_schema,
        audit_schema):

    spark.sql(f"""
    CREATE CATALOG IF NOT EXISTS {catalog}
    """)

    spark.sql(f"""
    CREATE SCHEMA IF NOT EXISTS
    {catalog}.{bronze_schema}
    """)

    spark.sql(f"""
    CREATE SCHEMA IF NOT EXISTS
    {catalog}.{silver_schema}
    """)

    spark.sql(f"""
    CREATE SCHEMA IF NOT EXISTS
    {catalog}.{gold_schema}
    """)

    spark.sql(f"""
    CREATE SCHEMA IF NOT EXISTS
    {catalog}.{audit_schema}
    """)