from google import genai

from app.application.use_cases.extract_document import (
    ExtractDocumentUseCase,
)
from app.domain.ports.document_extractor import (
    DocumentExtractorStrategy,
)
from app.infrastructure.configuration.settings import (
    get_settings,
    Settings,
)
from app.infrastructure.extractors.gemini.gemini_extractor import (
    GeminiExtractorStrategy,
)


class ExtractorFactory:

    @staticmethod
    def create(
        settings: Settings,
    ) -> DocumentExtractorStrategy:
        if settings.extractor_strategy == "gemini":
            client = genai.Client(
                api_key=settings.gemini_api_key,
            )
            return GeminiExtractorStrategy(
                client=client,
                model=settings.gemini_model,
            )

        raise ValueError(
            f"Unsupported extractor strategy: "
            f"{settings.extractor_strategy}"
        )

def get_extractor() -> DocumentExtractorStrategy:
    settings = get_settings()
    return ExtractorFactory.create(settings)

def get_extract_document_use_case() -> ExtractDocumentUseCase:
  return ExtractDocumentUseCase(
      extractor=get_extractor(),
  )