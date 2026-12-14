-- 1. Display the latest 20 transit events

SELECT *
FROM raw_transit_events
ORDER BY observed_at DESC
LIMIT 20;


-- 2. Count events by type

SELECT
    event_type,
    COUNT(*) AS total_events
FROM raw_transit_events
GROUP BY event_type
ORDER BY total_events DESC;


-- 3. Count events collected each day

SELECT
    DATE(observed_at) AS collection_date,
    COUNT(*) AS total_events
FROM raw_transit_events
GROUP BY DATE(observed_at)
ORDER BY collection_date;


-- 4. Count events collected each hour

SELECT
    DATE_TRUNC('hour', observed_at) AS collection_hour,
    COUNT(*) AS total_events
FROM raw_transit_events
GROUP BY collection_hour
ORDER BY collection_hour;


-- 5. Count unique MBTA records

SELECT
    COUNT(DISTINCT source_id) AS unique_records
FROM raw_transit_events;


-- 6. Find records with missing source IDs

SELECT *
FROM raw_transit_events
WHERE source_id IS NULL;


-- 7. Count stored events by type and date

SELECT
    event_type,
    DATE(observed_at) AS collection_date,
    COUNT(*) AS total_events
FROM raw_transit_events
GROUP BY event_type, DATE(observed_at)
ORDER BY collection_date, event_type;


-- 8. Display the latest event for each event type

SELECT DISTINCT ON (event_type)
    event_type,
    source_id,
    observed_at,
    attributes
FROM raw_transit_events
ORDER BY event_type, observed_at DESC;