FROM alpine:3.25@sha256:deacde40308b959536d03736c06b3d40e090189155a25fe244ec5c606cf9dc2e AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH=/opt/venv/bin:$PATH

RUN test "$(cut -d. -f1,2 /etc/alpine-release)" = 3.25 \
    && apk upgrade --no-cache \
    && apk add --no-cache python3 py3-onnxruntime py3-watchdog \
    && addgroup -g 10001 pdf2markdown \
    && adduser -u 10001 -G pdf2markdown -D -s /sbin/nologin pdf2markdown

FROM runtime AS dependencies

RUN apk add --no-cache py3-pip \
    && python3 -m venv --without-pip --system-site-packages /opt/venv

COPY requirements.txt /tmp/requirements.txt
# The system ONNX package brings SymPy 1.14, which requires mpmath < 1.4.
RUN /usr/bin/python3 -m pip --python /opt/venv install --no-cache-dir --only-binary=:all: \
        -r /tmp/requirements.txt mpmath==1.3.0 \
    && /usr/bin/python3 -m pip --python /opt/venv check \
    && python -c 'import onnxruntime, streamlit; from markitdown.converters import PdfConverter'

FROM runtime

COPY --from=dependencies /opt/venv /opt/venv
WORKDIR /app
COPY pdf2md.py .

USER 10001:10001
EXPOSE 8502

CMD ["streamlit", "run", "pdf2md.py", "--server.address=0.0.0.0", "--server.port=8502"]
