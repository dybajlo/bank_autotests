import requests


class ResponseSpecs:

    @staticmethod
    def check_status_code(
        response: requests.Response,
        expected_status: int
    ) -> None:
        assert response.status_code == expected_status, (
            f"Ожидали HTTP {expected_status}, "
            f"получили HTTP {response.status_code}"
        )