import json
from google import genai
from google.genai import types

from app.domain.entities.extraction import (
    ExtractedField,
    ExtractionResult,
)
from app.domain.ports.document_extractor import (
    DocumentExtractorStrategy,
)
from app.domain.value_objects.document import Document
from app.domain.value_objects.extraction_schema import (
    ExtractionSchema,
)


class GeminiExtractorStrategy(DocumentExtractorStrategy):

    def __init__(
        self,
        client: genai.Client,
        model: str,
    ):
        self.client = client
        self.model = model

    def _build_response_schema(self, schema: ExtractionSchema) -> dict:
        """
        Construye el JSON Schema compatible con Gemini a partir del ExtractionSchema.
        """
        properties = {}
        for field_name, field_info in schema.fields.items():
            if isinstance(field_info, dict):
                properties[field_name] = {
                    "type": field_info.get("type", "STRING").upper(),
                    "description": field_info.get("description", ""),
                }
            else:
                properties[field_name] = {
                    "type": "STRING",
                    "description": str(field_info),
                }

        return {
            "type": "OBJECT",
            "properties": properties,
            "required": list(properties.keys()),
        }

    def _build_prompt(self, schema: ExtractionSchema) -> str:
        """
        Genera el prompt con las instrucciones de extracción.
        """
        return (
            "Extrae con precisión la información del documento según la estructura solicitada. "
            "Asegúrate de retornar únicamente los datos que coincidan con la descripción de cada campo."
        )

    def _build_result(self, response, schema: ExtractionSchema) -> ExtractionResult:
        """
        Mapea la respuesta recibida de Gemini al Value Object o Entidad ExtractionResult.
        """
        # Parsear el texto devuelto por Gemini (que estará garantizado en JSON)
        raw_data = json.loads(response.text) if response.text else {}

        structured_fields = {
            key: {"name": key, "value": str(value) if value is not None else None}
            for key, value in raw_data.items()
        }

        return ExtractionResult(
            success=True,
            data=structured_fields
        )

    async def extract(
        self,
        document: Document,
        schema: ExtractionSchema,
    ) -> ExtractionResult:

        response_schema = self._build_response_schema(schema)

        prompt = self._build_prompt(schema)

        response = await self.client.aio.models.generate_content(
            model=self.model,
            contents=[
                prompt,
                {
                    "inline_data": {
                        "mime_type": document.mime_type,
                        "data": document.content,
                    }
                },
            ],
            config={
                "response_mime_type": "application/json",
                "response_schema": response_schema,
            },
        )

        return self._build_result(response, schema)