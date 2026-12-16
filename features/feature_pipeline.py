
from streaming.spark_session import create_spark_session
from streaming.kafka_consumer import read_kafka_stream
from streaming.transformations import (
    parse_kafka_messages,
    clean_transit_data,
)
from features.delay_features import calculate_estimated_arrival
from features.route_features import extract_route_features


def start_feature_pipeline():

    spark = create_spark_session("MBTAFeaturePipeline")

    kafka_stream = read_kafka_stream(spark)

    parsed = parse_kafka_messages(kafka_stream)

    cleaned = clean_transit_data(parsed)

    route_features = extract_route_features(cleaned)

    final_features = calculate_estimated_arrival(route_features)

    query = (
        final_features.writeStream
        .format("console")
        .outputMode("append")
        .option("truncate", "false")
        .option("checkpointLocation", "checkpoints/day3")
        .start()
    )

    print("MBTA feature pipeline started.")

    query.awaitTermination()


if __name__ == "__main__":
    start_feature_pipeline()
