from typing import Any

import requests
from pydantic import BaseModel, ValidationError

from foundation.crud_requester import CrudRequester
from foundation.endpoint import Endpoint
from foundation.specs.response_specs import ResponseSpecs


class ValidateCrudRequester(CrudRequester):

    def send(
        self,
        endpoint: Endpoint,
        headers: dict[str, str] | None = None,
        data: dict[str, Any] | BaseModel | None = None,
        expected_status: int = 200
    ) -> BaseModel | requests.Response:

        if data is not None and endpoint.request_model is not None:
            if isinstance(data, dict):
                data = endpoint.request_model.model_validate(data)

            elif not isinstance(data, endpoint.request_model):
                raise TypeError(
                    f"Для endpoint {endpoint.path} ожидалась модель "
                    f"{endpoint.request_model.__name__}, "
                    f"получен объект {type(data).__name__}"
                )

        if isinstance(data, BaseModel):
            data = data.model_dump(
                by_alias=True,
                mode="json"
            )

        response = super().send(
            endpoint=endpoint,
            headers=headers,
            data=data,
            expected_status=expected_status
        )

        ResponseSpecs.check_status_code(
            response=response,
            expected_status=expected_status
        )

        if (
            200 <= response.status_code < 300
            and endpoint.response_model is not None
        ):
            try:
                return endpoint.response_model.model_validate(
                    response.json()
                )
            except (ValidationError, ValueError) as error:
                raise ValueError(
                    f"Ошибка валидации ответа {endpoint.path}. "
                    f"JSON API: {response.text}"
                ) from error

        return response