
import json
from pathlib import Path

from streaming.spark_session import create_spark_session
from streaming.kafka_consumer import read_kafka_stream
from streaming.transformations import (
    parse_kafka_messages,
    clean_transit_data,
)
from data_quality.validation import validate_transit_data


def main():
    spark = create_spark_session("MBTADataQuality")

    # For this report, use a batch of records already stored in PostgreSQL
    # or a small local JSON dataset.
    input_path = "data/sample_transit_events.json"

    df = spark.read.json(input_path)

    report = validate_transit_data(df)

    Path("reports").mkdir(exist_ok=True)

    with open("reports/data_quality_report.json", "w") as file:
        json.dump(report, file, indent=4)

    print(json.dumps(report, indent=4))
    spark.stop()


if __name__ == "__main__":
    main()