import rstr
from dataclasses import dataclass


@dataclass
class CreationRule:
    regex: str



def generate_value(field):
    for item in field.metadata:
        if isinstance(item, CreationRule):
            return rstr.xeger(item.regex)

    return None


def generate_model(model):
    data = {}

    for name, field in model.model_fields.items():
        print(f"Проверяем поле: {name}")
        print(f"Метаданные: {field.metadata}")

        value = generate_value(field)

        if value is not None:
            data[name] = value
        elif name == "password":
            data[name] = "TestPassword123"
        elif name == "role":
            data[name] = "ROLE_USER"

    print("Итоговый словарь:", data)

    return model(**data)
    

