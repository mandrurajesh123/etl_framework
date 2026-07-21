from pyspark.sql.functions import trim
from pyspark.sql.functions import col


def remove_duplicates(df):

    return df.dropDuplicates()


def remove_duplicate_primary_key(df, primary_key):

    return df.dropDuplicates([primary_key])


def trim_columns(df):

    for field in df.schema.fields:

        if field.dataType.simpleString() == "string":

            df = df.withColumn(
                field.name,
                trim(col(field.name))
            )

    return df


def remove_null_primary_key(df, primary_key):

    return df.filter(col(primary_key).isNotNull())


def validate_record_count(df):

    if df.count() == 0:

        raise Exception("Empty DataFrame")

    return df