
from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    avg,
    count,
    col,
    window,
)


def calculate_rolling_metrics(df: DataFrame) -> DataFrame:
    """
    Calculate average estimated arrival horizon
    in five-minute event-time windows.
    """

    result = (
        df
        .filter(col("arrival_timestamp").isNotNull())
        .groupBy(
            window(col("kafka_timestamp"), "5 minutes"),
            col("route_id")
        )
        .agg(
            avg("estimated_arrival_minutes").alias(
                "average_eta_minutes"
            ),
            count("*").alias("prediction_count")
        )
    )

    return result
