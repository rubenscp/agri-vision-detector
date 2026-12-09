FROM python:3.12.3

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

# Dependências de sistema (ajuste conforme necessário)
RUN apt-get update && apt-get install -y --no-install-recommends \
        build-essential \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY src/ ./src/
ENV PYTHONPATH=/app/src

# Usuário não-root (útil em Podman/Docker; Apptainer usa o UID do usuário)
RUN useradd -m appuser && mkdir -p /data && chown -R appuser /app /data
USER appuser

ENTRYPOINT ["python", "-m", "meu_app.main"]