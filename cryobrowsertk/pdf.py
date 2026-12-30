from io import BytesIO
from threading import Lock

from pypdfium2 import PdfDocument

RESOLUTION = 200

_lock = Lock()


def pdf_to_png(content: bytes) -> bytes:
    with _lock:
        document = PdfDocument(content)
        try:
            image = document[0].render(scale=RESOLUTION / 72).to_pil()
        finally:
            document.close()
    output = BytesIO()
    image.save(output, 'PNG')
    return output.getvalue()
