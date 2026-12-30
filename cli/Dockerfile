FROM python:3.12-slim

LABEL org.opencontainers.image.title="CyberDB CLI"
LABEL org.opencontainers.image.source="https://github.com/m4ckDev/CyberDatabase"
LABEL org.opencontainers.image.licenses="Apache-2.0"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    CYBERDB_ROOT=/repository

WORKDIR /app

COPY pyproject.toml LICENSE NOTICE ./
COPY src/ ./src/

RUN python -m pip install --no-cache-dir . \
    && groupadd --gid 10001 cyberdb \
    && useradd --uid 10001 --gid 10001 --create-home cyberdb \
    && mkdir -p /workspace /repository /reports \
    && chown cyberdb:cyberdb /workspace /reports

USER cyberdb

WORKDIR /workspace

ENTRYPOINT ["cyberdb"]
CMD ["--help"]