
from pyspark.sql import SparkSession


def create_spark_session(app_name="MBTATransitStreaming"):
    """
    Create a local Spark session for MBTA transit processing.
    """

    spark = (
        SparkSession.builder
        .appName(app_name)
        .master("local[*]")
        .config("spark.sql.shuffle.partitions", "4")
        .config("spark.streaming.stopGracefullyOnShutdown", "true")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")

    return spark


if __name__ == "__main__":
    spark = create_spark_session()

    print("Spark session created successfully!")
    print("Spark version:", spark.version)

    spark.stop()
