from fastapi import FastAPI

from app.infrastructure.configuration.settings import (
    get_settings,
)
from app.interfaces.http.routes import router

# Importas tu Caso de Uso y las implementaciones/adaptadores de Infraestructura que requiera
from app.application.use_cases.extract_document import ExtractDocumentUseCase


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)

# Definir cómo se construye la instancia de ExtractDocumentUseCase
def get_extract_document_use_case() -> ExtractDocumentUseCase:
    # Si tu caso de uso recibe dependencias (como repositorios o adaptadores):
    # extractor_adapter = OpenAIExtractorAdapter()
    # return ExtractDocumentUseCase(extractor=extractor_adapter)
    
    # Si por el momento no requiere argumentos en el constructor:
    return ExtractDocumentUseCase()


# 3. Registrar la fábrica en las dependencias de FastAPI
app.dependency_overrides[ExtractDocumentUseCase] = get_extract_document_use_case

app.include_router(router)


@app.get("/health")
async def health() -> dict[str, str]:

    return {
        "status": "ok",
    }