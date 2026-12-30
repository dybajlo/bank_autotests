import random
import uuid

from types import UnionType
from typing import (
    Annotated,
    Any,
    TypeVar,
    Union,
    get_args,
    get_origin,
    get_type_hints,
)

import rstr

from pydantic import BaseModel


from generators.creation_rule import CreationRule


ModelT = TypeVar("ModelT", bound=BaseModel)


class RandomModelGenerator:

    def generate(self, model: type[ModelT]) -> ModelT:
        type_hints = get_type_hints(
            model,
            include_extras=True
        )

        data: dict[str, Any] = {}

        for name, field in model.model_fields.items():
            annotation = type_hints.get(name, field.annotation)

            data[name] = self._generate_value(
                annotation=annotation,
                field_info=field
            )

        return model.model_validate(data)

    def _generate_value(
        self,
        annotation: Any,
        field_info: Any = None
    ) -> Any:
        origin = get_origin(annotation)

        if origin is Annotated:
            base_type, *metadata = get_args(annotation)

            for item in metadata:
                if isinstance(item, CreationRule):
                    return rstr.xeger(item.regex)

            return self._generate_value(base_type, field_info)

        if origin in (Union, UnionType):
            possible_types = [
                item
                for item in get_args(annotation)
                if item is not type(None)
            ]

            if not possible_types:
                return None

            return self._generate_value(
                random.choice(possible_types),
                field_info
            )

        if origin is list:
            args = get_args(annotation)
            item_type = args[0] if args else str

            return [
                self._generate_value(item_type)
                for _ in range(random.randint(1, 3))
            ]

        if (
            isinstance(annotation, type)
            and issubclass(annotation, BaseModel)
        ):
            return self.generate(annotation)

        if annotation is str:
            return str(uuid.uuid4())

        if annotation is int:
            minimum = 1
            maximum = 10000

            if field_info is not None:
                for constraint in field_info.metadata:
                    if getattr(constraint, "ge", None) is not None:
                        minimum = max(minimum, constraint.ge)

                    if getattr(constraint, "gt", None) is not None:
                        minimum = max(minimum, constraint.gt + 1)

                    if getattr(constraint, "le", None) is not None:
                        maximum = min(maximum, constraint.le)

                    if getattr(constraint, "lt", None) is not None:
                        maximum = min(maximum, constraint.lt - 1)

            if minimum > maximum:
                raise ValueError(
                    f"Некорректный диапазон генерации int: "
                    f"{minimum}–{maximum}"
                )

            return random.randint(minimum, maximum)

        if annotation is float:
            minimum = 1.0
            maximum = 10000.0

            if field_info is not None:
                for constraint in field_info.metadata:
                    if getattr(constraint, "ge", None) is not None:
                        minimum = max(minimum, constraint.ge)

                    if getattr(constraint, "gt", None) is not None:
                        minimum = max(minimum, constraint.gt)

                    if getattr(constraint, "le", None) is not None:
                        maximum = min(maximum, constraint.le)

                    if getattr(constraint, "lt", None) is not None:
                        maximum = min(maximum, constraint.lt)

            if minimum > maximum:
                raise ValueError(
                    f"Некорректный диапазон генерации float: "
                    f"{minimum}–{maximum}"
                )

            return random.uniform(minimum, maximum)

        if annotation is bool:
            return random.choice([True, False])

        raise TypeError(
            f"Не поддерживается генерация типа: {annotation}"
        )