FROM python:3.11-slim-trixie@sha256:7032841967d07aa3353905945dc186901c89b6b319c61425f4439f677a4a8a34

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get upgrade -y \
    && rm -rf /var/lib/apt/lists/* \
    && groupadd --gid 10001 pdf2markdown \
    && useradd --uid 10001 --gid 10001 --create-home --no-log-init pdf2markdown

WORKDIR /app

COPY requirements.txt .

RUN python -m pip install --no-cache-dir --upgrade pip==26.3.1 \
    && python -m pip install --no-cache-dir -r requirements.txt \
    && python -m pip uninstall --yes pip setuptools wheel \
    && python -c 'import streamlit; from markitdown import MarkItDown'

COPY pdf2md.py .

USER 10001:10001
EXPOSE 8502

CMD ["streamlit", "run", "pdf2md.py", "--server.address=0.0.0.0", "--server.port=8502"]
