from core.response_specs import ResponseSpecs


class AuthSteps:
    def __init__(self, api_manager):
        self.requester = api_manager.auth

    def login(self, username, password):
        response = self.requester.login(
            username=username,
            password=password
        )

        ResponseSpecs.check_status_code(response, expected_status=200)

        token = response.json()["token"]
        return token