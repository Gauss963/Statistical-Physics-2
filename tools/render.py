"""Regenerate the comparison images from both PDFs, using PyMuPDF."""
from pathlib import Path
import pymupdf as fitz

root = Path(__file__).resolve().parents[1]
for name, label, count, space in [
    ('Statistical-Physics-2.pdf', 'old', 397, fitz.csGRAY),
    ('main.pdf', 'new', 316, fitz.csRGB),
]:
    with fitz.open(root/name) as document:
        if len(document) != count:
            raise ValueError(f'{name} must contain {count} pages for this concordance.')
        folder = root/'proof'/label
        folder.mkdir(parents=True, exist_ok=True)
        for i, page in enumerate(document, 1):
            # The original blank verso has repeated SOI/EOI markers.
            # Fix the stream in memory only, without saving the PDF.
            if label == 'old' and i == 394:
                images = page.get_images()
                if len(images) == 1:
                    ref = images[0][0]
                    raw = document.xref_stream_raw(ref)
                    if raw[572:576] == b'\xff\xd8\xff\xc0' and raw.endswith(b'\xff\xd9\xff\xd9'):
                        document.update_stream(ref, raw[:572]+raw[574:-2], compress=False)
                        document.xref_set_key(ref, 'Filter', '/DCTDecode')
            zoom = 1400/page.rect.height
            pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), colorspace=space)
            pix.save(folder/f'{i:03}.png')
        print(f'{count} pages rendered into {folder}')
