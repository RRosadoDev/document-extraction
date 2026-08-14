from typing import Literal

from pydantic import BaseModel, Field


FieldType = Literal[
    "string",
    "number",
    "integer",
    "boolean",
    "date",
]


class ExtractionField(BaseModel):

    type: FieldType

    description: str = Field(
        min_length=1,
    )


class ExtractionSchema(BaseModel):

    fields: dict[str, ExtractionField]

    model_config = {
        "extra": "forbid",
    }