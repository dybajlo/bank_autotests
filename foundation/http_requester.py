
from typing import Any

import requests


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
        return requests.request(
            method=method,
            url=f"{self.base_url}{endpoint}",
            headers=headers,
            json=data,
            timeout=10
        )
