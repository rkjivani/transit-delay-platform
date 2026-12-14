import pytest

from ingestion.validator import (
    validate_response,
    clean_records
)


def test_valid_response():

    response = {
        "data": []
    }

    assert validate_response(response) is True


def test_invalid_response():

    response = {}

    assert validate_response(response) is False


def test_response_data_must_be_list():

    response = {
        "data": "invalid"
    }

    assert validate_response(response) is False


def test_clean_empty_response():

    response = {
        "data": []
    }

    result = clean_records(response)

    assert result == []


def test_clean_vehicle_record():

    response = {

        "data": [

            {
                "id": "vehicle-123",

                "type": "vehicle",

                "attributes": {
                    "label": "1001",
                    "speed": 20
                }
            }
        ]
    }

    result = clean_records(response)

    assert len(result) == 1

    assert result[0]["id"] == "vehicle-123"

    assert result[0]["type"] == "vehicle"

    assert result[0]["attributes"]["label"] == "1001"

    assert result[0]["observed_at"] is not None


def test_invalid_data_raises_error():

    response = {
        "invalid": []
    }

    with pytest.raises(ValueError):

        clean_records(response)