from datetime import datetime, timezone


def validate_response(response):

    if not isinstance(response, dict):
        return False

    if "data" not in response:
        return False

    if not isinstance(response["data"], list):
        return False

    return True


def clean_records(response):

    if not validate_response(response):
        raise ValueError("Invalid MBTA API response")

    cleaned_records = []

    for record in response["data"]:

        attributes = record.get("attributes") or {}

        cleaned_record = {
            "id": record.get("id"),
            "type": record.get("type"),
            "attributes": attributes,
            "observed_at": datetime.now(
                timezone.utc
            ).isoformat()
        }

        cleaned_records.append(cleaned_record)

    return cleaned_records