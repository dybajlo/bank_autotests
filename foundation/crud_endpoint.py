from typing import Any, Protocol

import requests

from foundation.endpoint import Endpoint


class CrudEndpoint(Protocol):

    def post(
        self,
        endpoint: Endpoint,
        headers: dict[str, str] | None = None,
        data: dict[str, Any] | None = None,
        expected_status: int = 200
    ) -> requests.Response:
        ...

    def get(
        self,
        endpoint: Endpoint,
        headers: dict[str, str] | None = None,
        expected_status: int = 200
    ) -> requests.Response:
        ...

    def delete(
        self,
        endpoint: Endpoint,
        headers: dict[str, str] | None = None,
        expected_status: int = 200
    ) -> requests.Response:
        ...