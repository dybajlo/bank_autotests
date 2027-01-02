
from typing import Any

import requests

from foundation.specs.request_specs import RequestSpecs


class HttpRequester:

    def __init__(self, base_url: str) -> None:
        self.base_url = base_url

    def send(
        self,
        method: str,
        endpoint: str,
        headers: dict[str, str] | None = None,
        data: dict[str, Any] | None = None
    ) -> requests.Response:
        request_headers = {
            **RequestSpecs.HEADERS,
            **(headers or {})
        }

        return requests.request(
            method=method,
            url=f"{self.base_url}{endpoint}",
            headers=request_headers,
            json=data,
            timeout=10
        )
