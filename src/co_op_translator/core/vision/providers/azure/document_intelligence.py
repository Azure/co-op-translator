"""Document Intelligence Read OCR for the existing image translation renderer."""

from io import BytesIO
import math

from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.core.credentials import AzureKeyCredential
from PIL import Image, ImageDraw

from co_op_translator.config.vision_config.azure_computer_vision import (
    AzureAIVisionConfig,
)
from co_op_translator.core.vision.image_translator import ImageTranslator
from co_op_translator.utils.common.env_set_utils import run_with_env_set_fallback


def _create_client(endpoint, key):
    return DocumentIntelligenceClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(key),
        api_version="2024-11-30",
        polling_interval=1,
        connection_timeout=10,
        read_timeout=30,
    )


def _extract_lines(result):
    """Normalize pixel polygons and retain the least confident word in each line."""
    boxes = []
    for page in result.pages or []:
        if page.unit != "pixel":
            raise ValueError("Image translation requires OCR coordinates in pixels.")
        for line in page.lines or []:
            polygon = line.polygon or []
            if len(polygon) != 8 or not all(math.isfinite(p) for p in polygon):
                raise ValueError(
                    "Document Intelligence returned an invalid line polygon."
                )
            confidences = [
                word.confidence
                for word in page.words or []
                if word.confidence is not None
                and word.span is not None
                and any(
                    span.offset <= word.span.offset
                    and word.span.offset + word.span.length <= span.offset + span.length
                    for span in line.spans or []
                )
            ]
            boxes.append(
                {
                    "text": line.content,
                    "bounding_box": [round(p) for p in polygon],
                    "confidence": min(confidences, default=None),
                }
            )
    return boxes


def _analyze_image(client, image_data, timeout=120):
    poller = client.begin_analyze_document(
        "prebuilt-read", body=image_data, content_type="application/octet-stream"
    )
    result = poller.result(timeout=timeout)
    if result is None:
        raise TimeoutError("Document Intelligence Read did not complete in time.")
    return _extract_lines(result)


def _image_bytes(image_path):
    """Send the same pixel grid the renderer uses, including WebP/GIF inputs."""
    stream = BytesIO()
    with Image.open(image_path) as source:
        mode = (
            "RGBA"
            if source.mode in {"RGBA", "LA"} or "transparency" in source.info
            else "RGB"
        )
        frame = source.convert(mode)
        # Do not let EXIF orientation rotate OCR independently of the renderer.
        frame.info.clear()
        frame.save(stream, format="PNG")
    return stream.getvalue()


def check_document_intelligence(endpoint, key):
    """Validate the selected OCR service rather than probing Image Analysis."""
    image = Image.new("RGB", (200, 80), "white")
    ImageDraw.Draw(image).text((20, 25), "OCR check", fill="black")
    stream = BytesIO()
    image.save(stream, format="PNG")
    with _create_client(endpoint, key) as client:
        _analyze_image(client, stream.getvalue(), timeout=60)


class DocumentIntelligenceImageTranslator(ImageTranslator):
    """Use prebuilt-read while keeping the configured text model and renderer."""

    def get_image_analysis_client(self):
        return _create_client(
            AzureAIVisionConfig.get_endpoint(), AzureAIVisionConfig.get_api_key()
        )

    def extract_line_bounding_boxes(self, image_path):
        image_data = _image_bytes(image_path)

        def extract():
            with self.get_image_analysis_client() as client:
                return _analyze_image(client, image_data)

        return run_with_env_set_fallback(
            env_sets=AzureAIVisionConfig.get_env_sets(),
            group=AzureAIVisionConfig._GROUP,
            op_name="Document Intelligence Read",
            fn=extract,
        )
