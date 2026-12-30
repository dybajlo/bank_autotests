import json
from typing import Any

import allure
import requests

from foundation.crud_endpoint import CrudEndpoint
from foundation.endpoint import Endpoint
from foundation.http_requester import HttpRequester


class CrudRequester(CrudEndpoint):

    def __init__(self, base_url: str) -> None:
        self.http_requester: HttpRequester = HttpRequester(base_url)

    def send(
        self,
        endpoint: Endpoint,
        headers: dict[str, str] | None = None,
        data: dict[str, Any] | None = None,
        expected_status: int = 200
    ) -> requests.Response:

        with allure.step(
            f"HTTP {endpoint.method}: {endpoint.path}"
        ):
            if data is not None:
                allure.attach(
                    json.dumps(data, ensure_ascii=False, indent=4),
                    name="Request body",
                    attachment_type=allure.attachment_type.JSON
                )

            response = self.http_requester.send(
                method=endpoint.method,
                endpoint=endpoint.path,
                headers=headers,
                data=data
            )

            allure.attach(
                response.text,
                name="Response body",
                attachment_type=allure.attachment_type.TEXT
            )

            return response

    def post(
        self,
        endpoint: Endpoint,
        headers: dict[str, str] | None = None,
        data: dict[str, Any] | None = None,
        expected_status: int = 200
    ) -> requests.Response:
        return self.send(
            endpoint=endpoint,
            headers=headers,
            data=data,
            expected_status=expected_status
        )

    def get(
        self,
        endpoint: Endpoint,
        headers: dict[str, str] | None = None,
        expected_status: int = 200
    ) -> requests.Response:
        return self.send(
            endpoint=endpoint,
            headers=headers,
            expected_status=expected_status
        )

    def delete(
        self,
        endpoint: Endpoint,
        headers: dict[str, str] | None = None,
        expected_status: int = 200
    ) -> requests.Response:
        return self.send(
            endpoint=endpoint,
            headers=headers,
            expected_status=expected_status
        )