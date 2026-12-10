import json
import time
import logging

from kafka import KafkaProducer

from ingestion.mbta_client import MBTAClient
from ingestion.validator import clean_records

from ingestion.config import (
    KAFKA_BOOTSTRAP_SERVERS,
    POLL_INTERVAL,
    VEHICLE_TOPIC,
    PREDICTION_TOPIC,
    ALERT_TOPIC
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def create_producer():

    return KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        value_serializer=lambda value: json.dumps(
            value
        ).encode("utf-8"),
        retries=5,
        acks="all"
    )


def publish_events(producer, client):

    endpoints = {
        "vehicles": VEHICLE_TOPIC,
        "predictions": PREDICTION_TOPIC,
        "alerts": ALERT_TOPIC
    }

    for endpoint, topic in endpoints.items():

        try:

            response = client.get_data(
                endpoint,
                params={"page[limit]": 100}
            )

            records = clean_records(response)

            for record in records:

                producer.send(
                    topic,
                    value=record
                )

            producer.flush()

            logger.info(
                "Published %s events to %s",
                len(records),
                topic
            )

        except Exception as error:

            logger.exception(
                "Failed to collect %s: %s",
                endpoint,
                error
            )


def main():

    client = MBTAClient()

    producer = create_producer()

    logger.info("Starting MBTA data ingestion")

    try:

        while True:

            publish_events(
                producer,
                client
            )

            time.sleep(POLL_INTERVAL)

    except KeyboardInterrupt:

        logger.info("Stopping ingestion process")

    finally:

        producer.flush()
        producer.close()


if __name__ == "__main__":
    main()