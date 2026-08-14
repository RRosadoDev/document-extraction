import json
from fastapi import APIRouter, Depends, File, UploadFile, Form

from app.application.use_cases.extract_document import (
    ExtractDocumentUseCase,
)
from app.domain.entities.extraction import ExtractionResult
from app.domain.value_objects.document import Document
from app.domain.value_objects.extraction_schema import (
    ExtractionSchema,
)
from app.infrastructure.factories.extractor_factory import (
    get_extract_document_use_case,
)


router = APIRouter()

SCHEMA_FORM_EXAMPLE = {
    "fields": {
        "fecha_emision": {
            "type": "string",
            "description": "Fecha de emision de la guia de remision (YYYY-MM-DD)"
        },
        "numero_guia": {
            "type": "string",
            "description": "Numero de serie y correlativo del documento"
        }
    }
}

@router.post(
    "/documents/extract",
    response_model=ExtractionResult,
)
async def extract_document(
    document: UploadFile = File(...),
    schema: str = Form(
        ...,
        description=(
            "Estructura JSON (Stringified) que define qué campos extraer. "
            "Formato esperado:\n\n"
            "```json\n" + json.dumps(SCHEMA_FORM_EXAMPLE, indent=2) + "\n```"
        ),
        openapi_examples={
            "Extracción Básica": {
                "summary": "Ejemplo para extraer fecha de emisión y número de guía",
                "value": json.dumps(SCHEMA_FORM_EXAMPLE),
            }
        },
    ),
    use_case: ExtractDocumentUseCase = Depends(get_extract_document_use_case),
):

    extraction_schema = ExtractionSchema.model_validate_json(schema)

    document_data = Document(
        content=await document.read(),
        mime_type=document.content_type or "application/octet-stream",
        filename=document.filename,
    )

    return await use_case.execute(
        document=document_data,
        schema=extraction_schema,
    )