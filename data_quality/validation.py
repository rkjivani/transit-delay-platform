
from pyspark.sql import DataFrame
from pyspark.sql.functions import col, count, when


def validate_transit_data(df: DataFrame) -> dict:
    """Return basic data-quality statistics."""

    total = df.count()

    missing_ids = df.filter(
        col("event_id").isNull()
    ).count()

    missing_types = df.filter(
        col("event_type").isNull()
    ).count()

    return {
        "total_records": total,
        "missing_event_ids": missing_ids,
        "missing_event_types": missing_types,
        "valid_records": total - missing_ids - missing_types,
    }


def missing_value_report(df: DataFrame) -> DataFrame:
    """Count missing values in every column."""

    expressions = [
        count(
            when(col(c).isNull(), c)
        ).alias(c)
        for c in df.columns
    ]

    return df.agg(*expressions)