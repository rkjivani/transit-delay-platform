# Project Overview

## 1. Problem Statement

Public transportation systems can experience delays due
to traffic, operational conditions, and service disruptions.

Passengers benefit from timely transit information, while
transportation operators need data to understand service
performance.

## 2. Proposed Solution

This project develops a real-time MBTA transit monitoring
and delay prediction platform.

The system collects live transit information, processes
incoming events, stores historical observations, and uses
machine learning to estimate delay risk.

## 3. System Architecture

MBTA API
    |
    v
Python Data Ingestion
    |
    v
Apache Kafka
    |
    v
Apache Spark
    |
    v
PostgreSQL
    |
    v
Machine Learning
    |
    v
FastAPI
    |
    v
Streamlit Dashboard

## 4. Main Components

- API ingestion
- Kafka event streaming
- Spark data processing
- PostgreSQL storage
- Feature engineering
- Delay prediction
- Anomaly detection
- REST API
- Interactive dashboard

## 5. Expected Outcome

A working application that monitors available MBTA transit
information and provides data analysis and delay-risk
predictions based on collected historical observations.

## 6. Limitations

Prediction quality depends on the availability and quality
of historical data and reliable delay labels.