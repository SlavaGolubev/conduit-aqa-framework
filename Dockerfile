FROM ubuntu:latest

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-cache

RUN uv run playwright install --with-deps chromium

COPY . .

CMD ["uv", "run", "pytest", "-n", "4"]