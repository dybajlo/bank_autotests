from dataclasses import dataclass
from typing import Any, TypeVar

import rstr

from pydantic import BaseModel
from pydantic.fields import FieldInfo


ModelT = TypeVar("ModelT", bound=BaseModel)


@dataclass
class CreationRule:
    regex: str


def generate_value(field: FieldInfo) -> Any:
    for item in field.metadata:
        if isinstance(item, CreationRule):
            return rstr.xeger(item.regex)

    return None


def generate_model(model: type[ModelT]) -> ModelT:
    data: dict[str, Any] = {}

    for name, field in model.model_fields.items():
        value = generate_value(field)

        if value is not None:
            data[name] = value
        elif name == "password":
            data[name] = "Pas!sw0rd1"
        elif name == "role":
            data[name] = "ROLE_USER"

    return model(**data)