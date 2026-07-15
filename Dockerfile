FROM python:3.13-slim

WORKDIR /usr/src/app

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
COPY pyproject.toml uv.lock /usr/src/app/

RUN uv sync --frozen --no-dev --no-install-project

COPY . /usr/src/app

ENV PATH="/usr/src/app/.venv/bin:$PATH"
ENV PYTHONPATH=/usr/src/app

EXPOSE 9000

CMD ["uvicorn", "app.config.fastapi_app:create_app", "--factory", "--host", "0.0.0.0", "--port", "9000"]
