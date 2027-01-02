from typing import Annotated

from pydantic import BaseModel

from generators.creation_rule import CreationRule
from generators.model_generator import RandomModelGenerator


class Address(BaseModel):
    city: str
    house_number: int


class GenerationExample(BaseModel):
    username: Annotated[
        str,
        CreationRule(regex=r"user[a-z]{3}[0-9]{4}")
    ]
    age: int
    rating: float
    is_active: bool
    tags: list[str]
    address: Address
    optional_name: str | None
    optional_age: int | None


generator = RandomModelGenerator()

example = generator.generate(GenerationExample)

print(example.model_dump())