import json

from kafka import KafkaProducer

from ingestion.config import KAFKA_BOOTSTRAP_SERVERS


def create_kafka_producer():

    producer = KafkaProducer(

        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,

        value_serializer=lambda value: json.dumps(
            value
        ).encode("utf-8"),

        retries=5,

        acks="all",

        request_timeout_ms=30000
    )

    return producer