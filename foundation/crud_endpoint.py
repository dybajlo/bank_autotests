
from typing import Any, Protocol

import requests

from foundation.endpoint import Endpoint


class CrudEndpoint(Protocol):

    def post(
        self,
        endpoint: Endpoint,
        headers: dict[str, str] | None = None,
        data: dict[str, Any] | None = None
    ) -> requests.Response:
        ...

    def get(
        self,
        endpoint: Endpoint,
        headers: dict[str, str] | None = None
    ) -> requests.Response:
        ...

    def delete(
        self,
        endpoint: Endpoint,
        headers: dict[str, str] | None = None
    ) -> requests.Response:
        ...
