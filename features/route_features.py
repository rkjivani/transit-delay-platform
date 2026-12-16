
from pyspark.sql import DataFrame
from pyspark.sql.functions import col, when


def extract_route_features(df: DataFrame) -> DataFrame:
    """
    Extract route, stop, direction and trip information.
    """

    result = df.withColumn(
        "route_id",
        col("attributes").getItem("route_id")
    )

    result = result.withColumn(
        "stop_id",
        col("attributes").getItem("stop_id")
    )

    result = result.withColumn(
        "direction_id",
        col("attributes").getItem("direction_id")
    )

    result = result.withColumn(
        "trip_id",
        col("attributes").getItem("trip_id")
    )

    return result