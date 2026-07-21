from datetime import datetime


def current_timestamp():

    return datetime.now()


def generate_batch_id():

    return datetime.now().strftime("%Y%m%d_%H%M%S")


def duration(start_time, end_time):

    return (end_time - start_time).total_seconds()


def table_exists(spark, table_name):

    return spark.catalog.tableExists(table_name)


def schema_exists(spark, catalog, schema):

    result = spark.sql(f"""

    SHOW SCHEMAS IN {catalog}

    """)

    schemas = [row.namespace for row in result.collect()]

    return schema in schemas