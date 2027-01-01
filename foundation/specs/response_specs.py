
import requests

from foundation.endpoint import Endpoint


class ResponseSpecs:

    @staticmethod
    def check_status_code(
        response: requests.Response,
        endpoint: Endpoint
    ) -> None:
        expected_status = endpoint.expected_status

        assert response.status_code == expected_status, (
            f"Ожидали HTTP {expected_status} для "
            f"{endpoint.method} {endpoint.path}, "
            f"получили HTTP {response.status_code}"
        )
