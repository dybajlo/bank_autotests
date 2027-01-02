from steps.base_steps import BaseSteps
from foundation.specs.request_specs import RequestSpecs
from foundation.models.request_models import LoginRequest
from foundation.models.response_models import LoginResponse


class AuthSteps(BaseSteps):

    def login(self, username: str, password: str) -> str:
        response: LoginResponse = self.requester.post(
            endpoint=RequestSpecs.LOGIN,
            data=LoginRequest(
                username=username,
                password=password
            )
        )
        return response.token