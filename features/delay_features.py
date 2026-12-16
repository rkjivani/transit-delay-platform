
from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    col,
    current_timestamp,
    unix_timestamp,
    when,
)


def calculate_estimated_arrival(df: DataFrame) -> DataFrame:
    """
    Calculate estimated minutes until predicted arrival.

    This is an ETA horizon, not actual transit delay.
    """

    arrival_column = col("attributes").getItem("arrival_time")

    result = df.withColumn(
        "arrival_timestamp",
        arrival_column.cast("timestamp")
    )

    result = result.withColumn(
        "estimated_arrival_minutes",
        when(
            col("arrival_timestamp").isNotNull(),
            (
                unix_timestamp(col("arrival_timestamp"))
                - unix_timestamp(current_timestamp())
            ) / 60
        )
    )

    return result