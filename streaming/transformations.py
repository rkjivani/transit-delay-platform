
from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    col,
    from_json,
    current_timestamp,
    to_timestamp,
    when,
    trim,
)
from pyspark.sql.types import (
    StructType,
    StructField,
    StringType,
    MapType,
)


# Structure of the messages produced by ingestion/producer.py
EVENT_SCHEMA = StructType([
    StructField("id", StringType(), True),
    StructField("type", StringType(), True),
    StructField(
        "attributes",
        MapType(StringType(), StringType()),
        True
    ),
    StructField("observed_at", StringType(), True),
])


def parse_kafka_messages(kafka_df: DataFrame) -> DataFrame:
    """
    Convert Kafka JSON messages into structured Spark columns.
    """

    parsed_df = kafka_df.select(
        col("topic"),
        col("timestamp").alias("kafka_timestamp"),
        from_json(
            col("value").cast("string"),
            EVENT_SCHEMA
        ).alias("event")
    )

    return parsed_df.select(
        col("topic"),
        col("kafka_timestamp"),
        col("event.id").alias("event_id"),
        col("event.type").alias("event_type"),
        col("event.attributes").alias("attributes"),
        col("event.observed_at").alias("observed_at")
    )


def clean_transit_data(df: DataFrame) -> DataFrame:
    """
    Remove invalid records and normalize event fields.
    """

    cleaned_df = (
        df
        .filter(col("event_id").isNotNull())
        .filter(col("event_type").isNotNull())
        .withColumn(
            "event_id",
            trim(col("event_id"))
        )
        .withColumn(
            "event_type",
            trim(col("event_type"))
        )
        .withColumn(
            "observed_at",
            to_timestamp(col("observed_at"))
        )
        .withColumn(
            "processed_at",
            current_timestamp()
        )
    )

    return cleaned_df


def remove_duplicate_events(df: DataFrame) -> DataFrame:
    """
    Remove duplicate event IDs within the current DataFrame.
    """

    return df.dropDuplicates(["event_id"])