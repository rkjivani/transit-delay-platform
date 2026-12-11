CREATE TABLE IF NOT EXISTS raw_transit_events (

    event_id BIGSERIAL PRIMARY KEY,

    source_id VARCHAR(100),

    event_type VARCHAR(50) NOT NULL,

    attributes JSONB NOT NULL,

    observed_at TIMESTAMPTZ NOT NULL,

    inserted_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);


CREATE INDEX IF NOT EXISTS idx_event_type
ON raw_transit_events(event_type);


CREATE INDEX IF NOT EXISTS idx_observed_at
ON raw_transit_events(observed_at);


CREATE INDEX IF NOT EXISTS idx_source_id
ON raw_transit_events(source_id);