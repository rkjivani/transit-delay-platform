
from pyspark.sql import DataFrame
from pyspark.sql.functions import count, col


def find_duplicate_events(df: DataFrame) -> DataFrame:
    """Find event IDs that appear more than once."""

    return (
        df.groupBy("event_id")
        .agg(count("*").alias("record_count"))
        .filter(col("record_count") > 1)
    )


def remove_duplicates(df: DataFrame) -> DataFrame:
    """Remove duplicate event IDs from a batch."""

    return df.dropDuplicates(["event_id"])