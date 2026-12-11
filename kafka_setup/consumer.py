import json

from kafka import KafkaConsumer

from ingestion.config import (
    KAFKA_BOOTSTRAP_SERVERS,
    VEHICLE_TOPIC,
    PREDICTION_TOPIC,
    ALERT_TOPIC
)


def create_kafka_consumer(group_id="transit-consumer"):

    consumer = KafkaConsumer(

        VEHICLE_TOPIC,
        PREDICTION_TOPIC,
        ALERT_TOPIC,

        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,

        group_id=group_id,

        auto_offset_reset="earliest",

        enable_auto_commit=True,

        value_deserializer=lambda value: json.loads(
            value.decode("utf-8")
        )
    )

    return consumer


if __name__ == "__main__":

    consumer = create_kafka_consumer()

    print("Listening for MBTA events...")

    for message in consumer:

        print("Topic:", message.topic)
        print("Event:", message.value)