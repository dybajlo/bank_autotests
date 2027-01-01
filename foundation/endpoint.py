
from dataclasses import dataclass

from pydantic import BaseModel


@dataclass
class Endpoint:
    path: str
    method: str
    request_model: type[BaseModel] | None = None
    response_model: type[BaseModel] | None = None
    expected_status: int = 200
