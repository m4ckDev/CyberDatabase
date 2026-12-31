FROM python:3.12-alpine@sha256:3ed2b2d6f92e4b4fce1ae0ea0e6759f05799626387ec288962e947565ab7d3dc

LABEL org.opencontainers.image.title="CyberDB CLI"
LABEL org.opencontainers.image.source="https://github.com/m4ckDev/CyberDatabase"
LABEL org.opencontainers.image.licenses="Apache-2.0"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    CYBERDB_ROOT=/repository

WORKDIR /app

COPY pyproject.toml LICENSE NOTICE ./
COPY src/ ./src/

RUN apk upgrade --no-cache \
    && python -m pip install --no-cache-dir . \
    && addgroup -g 10001 cyberdb \
    && adduser -D -u 10001 -G cyberdb cyberdb \
    && mkdir -p /workspace /repository /reports \
    && chown cyberdb:cyberdb /workspace /reports

USER cyberdb

WORKDIR /workspace

ENTRYPOINT ["cyberdb"]
CMD ["--help"]