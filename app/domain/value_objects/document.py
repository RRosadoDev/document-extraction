from dataclasses import dataclass
from enum import Enum

class DocumentType(str, Enum):
    IMAGE = "image"
    PDF = "pdf"


@dataclass(frozen=True)
class Document:

    content: bytes
    mime_type: str
    filename: str | None = None