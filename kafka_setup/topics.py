from kafka.admin import (
    KafkaAdminClient,
    NewTopic
)

from ingestion.config import KAFKA_BOOTSTRAP_SERVERS


TOPICS = [
    "transit.vehicles",
    "transit.predictions",
    "transit.alerts"
]


def create_topics():

    admin = KafkaAdminClient(

        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,

        client_id="transit-admin"
    )

    try:

        existing_topics = admin.list_topics()

        topics_to_create = []

        for topic in TOPICS:

            if topic not in existing_topics:

                topics_to_create.append(
                    NewTopic(
                        name=topic,
                        num_partitions=1,
                        replication_factor=1
                    )
                )

        if topics_to_create:

            admin.create_topics(
                new_topics=topics_to_create,
                validate_only=False
            )

            print("Kafka topics created.")

        else:

            print("All Kafka topics already exist.")

    finally:

        admin.close()


if __name__ == "__main__":

    create_topics()