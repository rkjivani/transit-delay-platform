import os
from dotenv import load_dotenv

load_dotenv()

# MBTA API configuration

MBTA_BASE_URL = os.getenv(
    "MBTA_BASE_URL",
    "https://api-v3.mbta.com"
)

MBTA_API_KEY = os.getenv("MBTA_API_KEY")

# Data collection interval in seconds

POLL_INTERVAL = int(
    os.getenv("POLL_INTERVAL", "60")
)

# Kafka configuration

KAFKA_BOOTSTRAP_SERVERS = os.getenv(
    "KAFKA_BOOTSTRAP_SERVERS",
    "localhost:9092"
)

# Kafka topics

VEHICLE_TOPIC = "transit.vehicles"
PREDICTION_TOPIC = "transit.predictions"
ALERT_TOPIC = "transit.alerts"