# Kafka Setup

## Purpose

Apache Kafka is used to receive and distribute live MBTA
transit events.

## Kafka Topics

1. transit.vehicles
2. transit.predictions
3. transit.alerts

## Services

- Zookeeper
- Kafka broker

## Start Kafka

From the project root:

docker compose up -d

## Create Topics

python -m kafka.topics

## Verify Containers

docker compose ps

## Stop Services

docker compose down