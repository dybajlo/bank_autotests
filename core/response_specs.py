class ResponseSpecs:

    @staticmethod
    def check_status_code(response, expected_status):
        assert response.status_code == expected_status, (
            f"Ожидали HTTP {expected_status},"
            f"Получили HTTP {response.status_code}"
        )