import io
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch

from PIL import Image


def sample_pdf(content=b"BT /F1 14 Tf 40 720 Td (Prueba de conversion) Tj ET"):
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R "
        b"/Resources << /Font << /F1 5 0 R >> >> >>",
        b"<< /Length %d >>\nstream\n%s\nendstream" % (len(content), content),
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]
    document = bytearray(b"%PDF-1.4\n")
    offsets = []
    for number, obj in enumerate(objects, 1):
        offsets.append(len(document))
        document.extend(b"%d 0 obj\n%s\nendobj\n" % (number, obj))
    xref = len(document)
    document.extend(b"xref\n0 6\n0000000000 65535 f \n")
    for offset in offsets:
        document.extend(b"%010d 00000 n \n" % offset)
    document.extend(b"trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % xref)
    return bytes(document)


class PdfUploadTests(unittest.TestCase):
    def run_upload(self, data, name):
        upload = io.BytesIO(data)
        upload.name = name
        with (
            patch("streamlit.file_uploader", return_value=upload),
            patch("streamlit.title"),
            patch("streamlit.error") as error,
            patch("streamlit.text_area") as preview,
            patch("streamlit.download_button") as download,
        ):
            runpy.run_path(str(Path(__file__).resolve().parents[1] / "pdf2md.py"))
        return error, preview, download

    def test_pdf_text_is_previewed_and_downloadable(self):
        error, preview, download = self.run_upload(sample_pdf(), "Reporte.PDF")
        error.assert_not_called()
        self.assertIn("Prueba de conversion", preview.call_args.args[1])
        self.assertIn("Prueba de conversion", download.call_args.args[1])
        self.assertEqual(download.call_args.kwargs["file_name"], "Reporte.md")

    def test_invalid_and_truncated_pdfs_show_an_error(self):
        for data in (b"plain text", b"%PDF-1.4\ntruncated"):
            with self.subTest(data=data):
                error, preview, download = self.run_upload(data, "invalid.pdf")
                error.assert_called_once()
                preview.assert_not_called()
                download.assert_not_called()

    def test_table_content_is_retained(self):
        content = (
            b"BT /F1 12 Tf 40 720 Td (Product) Tj 120 0 Td (Quantity) Tj 120 0 Td (Price) Tj ET\n"
            b"BT /F1 12 Tf 40 705 Td (Apple) Tj 120 0 Td (3) Tj 120 0 Td (20) Tj ET\n"
            b"BT /F1 12 Tf 40 690 Td (Pear) Tj 120 0 Td (2) Tj 120 0 Td (30) Tj ET"
        )
        error, _, download = self.run_upload(sample_pdf(content), "table.pdf")
        error.assert_not_called()
        markdown = download.call_args.args[1]
        for value in ("Product", "Quantity", "Price", "Apple", "Pear"):
            self.assertIn(value, markdown)

    def test_image_only_pdf_does_not_invent_text(self):
        document = io.BytesIO()
        Image.new("RGB", (32, 32), "white").save(document, "PDF")
        error, _, download = self.run_upload(document.getvalue(), "scan.pdf")
        error.assert_not_called()
        self.assertEqual(download.call_args.args[1].strip(), "")


if __name__ == "__main__":
    unittest.main()
