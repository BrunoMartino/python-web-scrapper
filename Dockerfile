FROM python:3.11-slim-bookworm

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Metadados e dependências (camada em cache enquanto o pyproject não mudar)
COPY pyproject.toml README.md ./
COPY main.py log.py schema.py ./

RUN uv pip install --system --no-cache .

# Restante do código (sites/, database/, etc.)
COPY . .

CMD ["python", "main.py"]