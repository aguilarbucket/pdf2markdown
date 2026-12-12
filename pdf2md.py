from pathlib import Path

import streamlit as st
from markitdown import MarkItDown, MarkItDownException, StreamInfo
from markitdown.converters import PdfConverter

st.title("PDF → Markdown")

pdf = st.file_uploader("Sube un PDF", type=["pdf"])

if pdf is not None:
    pdf.seek(0)
    if b"%PDF-" not in pdf.read(1024):
        st.error("El archivo no parece ser un PDF válido.")
    else:
        pdf.seek(0)
        try:
            converter = MarkItDown(enable_builtins=False, enable_plugins=False)
            converter.register_converter(PdfConverter())
            result = converter.convert_stream(
                pdf, stream_info=StreamInfo(extension=".pdf", mimetype="application/pdf")
            )
        except MarkItDownException:
            st.error("No se pudo convertir el PDF. Comprueba que se abra y no esté protegido.")
        else:
            markdown = result.markdown
            st.text_area("Preview", markdown[:5000], height=300)
            st.download_button(
                "Descargar Markdown",
                markdown,
                file_name=Path(pdf.name).with_suffix(".md").name,
                mime="text/markdown",
            )
