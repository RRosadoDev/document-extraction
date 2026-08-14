from typing import Any

from pydantic import BaseModel


class ExtractedField(BaseModel):

    value: Any
    confidence: float | None = None


class ExtractionResult(BaseModel):

    success: bool

    data: dict[str, ExtractedField]

    metadata: dict[str, Any] = {}