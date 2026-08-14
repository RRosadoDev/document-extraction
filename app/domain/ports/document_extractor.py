from abc import ABC, abstractmethod

from app.domain.entities.extraction import ExtractionResult
from app.domain.value_objects.document import Document
from app.domain.value_objects.extraction_schema import ExtractionSchema


class DocumentExtractorStrategy(ABC):

    @abstractmethod
    async def extract(
        self,
        document: Document,
        schema: ExtractionSchema,
    ) -> ExtractionResult:
        pass