import json
import logging

from kafka import KafkaConsumer
from psycopg2.extras import Json

from database.connection import get_connection

from ingestion.config import (
    KAFKA_BOOTSTRAP_SERVERS,
    VEHICLE_TOPIC,
    PREDICTION_TOPIC,
    ALERT_TOPIC
)


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def insert_event(record, connection):

    query = """
        INSERT INTO raw_transit_events
        (
            source_id,
            event_type,
            attributes,
            observed_at
        )
        VALUES (%s, %s, %s, %s)
    """

    with connection.cursor() as cursor:

        cursor.execute(
            query,
            (
                record.get("id"),
                record.get("type"),
                Json(record.get("attributes", {})),
                record.get("observed_at")
            )
        )


def main():

    consumer = KafkaConsumer(

        VEHICLE_TOPIC,
        PREDICTION_TOPIC,
        ALERT_TOPIC,

        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,

        group_id="postgres-storage-group",

        auto_offset_reset="earliest",

        enable_auto_commit=False,

        value_deserializer=lambda value: json.loads(
    value.decode("utf-8")
)
    )

    connection = get_connection()

    logger.info("Starting Kafka to PostgreSQL storage.")

    try:

        for message in consumer:

            try:

                insert_event(
                    message.value,
                    connection
                )

                connection.commit()

                consumer.commit()

                logger.info(
                    "Stored event from topic %s",
                    message.topic
                )

            except Exception:

                connection.rollback()

                logger.exception(
                    "Failed to store event"
                )

    except KeyboardInterrupt:

        logger.info("Stopping database consumer.")

    finally:

        consumer.close()
        connection.close()


if __name__ == "__main__":

    main()