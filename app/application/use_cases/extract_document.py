from app.domain.entities.extraction import ExtractionResult
from app.domain.ports.document_extractor import DocumentExtractorStrategy
from app.domain.value_objects.document import Document
from app.domain.value_objects.extraction_schema import ExtractionSchema


class ExtractDocumentUseCase:

    def __init__(
        self,
        extractor: DocumentExtractorStrategy,
    ):
        self.extractor = extractor

    async def execute(
        self,
        document: Document,
        schema: ExtractionSchema,
    ) -> ExtractionResult:

        return await self.extractor.extract(
            document=document,
            schema=schema,
        )