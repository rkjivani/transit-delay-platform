
from streaming.spark_session import create_spark_session
from streaming.kafka_consumer import read_kafka_stream

from streaming.transformations import (
    parse_kafka_messages,
    clean_transit_data,
    remove_duplicate_events,
)


def start_streaming():

    spark = create_spark_session()

    kafka_stream = read_kafka_stream(spark)

    parsed_stream = parse_kafka_messages(kafka_stream)

    cleaned_stream = clean_transit_data(parsed_stream)

    # Note: This is a demonstration deduplication step.
    # Production streaming deduplication needs event-time
    # watermarks and a suitable state-retention strategy.
    result_stream = cleaned_stream

    query = (
        result_stream.writeStream
        .format("console")
        .outputMode("append")
        .option("truncate", "false")
        .option("checkpointLocation", "checkpoints/day2")
        .start()
    )

    print("MBTA transformation pipeline started.")

    query.awaitTermination()


if __name__ == "__main__":
    start_streaming()