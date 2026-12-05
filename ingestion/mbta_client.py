import requests

from ingestion.config import (
    MBTA_BASE_URL,
    MBTA_API_KEY
)


class MBTAClient:

    def __init__(self):

        self.base_url = MBTA_BASE_URL

        self.session = requests.Session()

        if MBTA_API_KEY:
            self.session.headers.update({
                "x-api-key": MBTA_API_KEY
            })

    def get_data(self, endpoint, params=None):

        url = f"{self.base_url}/{endpoint}"

        response = self.session.get(
            url,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        return response.json()

    def get_vehicles(self):

        return self.get_data(
            "vehicles",
            params={"page[limit]": 100}
        )

    def get_predictions(self, route_id="Red"):
        return self.get_data(
        "predictions",
        params={
            "filter[route]": route_id,
            "page[limit]": 100}
        )

    def get_alerts(self):

        return self.get_data(
            "alerts",
            params={"page[limit]": 100}
        )