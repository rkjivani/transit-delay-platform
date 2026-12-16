
from pyspark.sql import DataFrame, SparkSession

from ingestion.config import (
    KAFKA_BOOTSTRAP_SERVERS,
    VEHICLE_TOPIC,
    PREDICTION_TOPIC,
    ALERT_TOPIC,
)


def read_kafka_stream(spark: SparkSession) -> DataFrame:
    """
    Read MBTA events from Kafka using Spark Structured Streaming.
    """

    topics = ",".join([
        VEHICLE_TOPIC,
        PREDICTION_TOPIC,
        ALERT_TOPIC,
    ])

    kafka_stream = (
        spark.readStream
        .format("kafka")
        .option("kafka.bootstrap.servers", KAFKA_BOOTSTRAP_SERVERS)
        .option("subscribe", topics)
        .option("startingOffsets", "latest")
        .option("failOnDataLoss", "false")
        .load()
    )

    return kafka_stream


if __name__ == "__main__":
    from streaming.spark_session import create_spark_session

    spark = create_spark_session()
    stream = read_kafka_stream(spark)

    stream.selectExpr(
        "CAST(key AS STRING) AS message_key",
        "CAST(value AS STRING) AS message_value",
        "topic",
        "timestamp",
    ).writeStream \
        .format("console") \
        .outputMode("append") \
        .option("truncate", "false") \
        .start() \
        .awaitTermination()