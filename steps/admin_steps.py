from dataclasses import replace

import requests

from steps.base_steps import BaseSteps
from foundation.specs.request_specs import RequestSpecs
from foundation.models.request_models import CreateUserRequest
from foundation.models.response_models import CreateUserResponse


class AdminSteps(BaseSteps):

    def create_user(
        self,
        headers: dict[str, str],
        data: CreateUserRequest,
        expected_status: int = 200
    ) -> CreateUserResponse:
        return self.requester.post(
            endpoint=RequestSpecs.CREATE_USER,
            headers=headers,
            data=data,
            expected_status=expected_status
        )

    def delete_user(
        self,
        headers: dict[str, str],
        user_id: int,
        expected_status: int = 200
    ) -> requests.Response:
        endpoint = replace(
            RequestSpecs.DELETE_USER,
            path=RequestSpecs.DELETE_USER.path.format(id=user_id)
        )

        return self.requester.delete(
            endpoint=endpoint,
            headers=headers,
            expected_status=expected_status
        )