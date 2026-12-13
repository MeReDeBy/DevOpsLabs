FROM python:3.12

WORKDIR /app

RUN pip install pdm

# Копируем зависимости
COPY pyproject.toml pdm.lock ./
COPY README.md ./
COPY src ./src

# Устанавливаем сам проект
RUN pdm install --prod --no-editable

# Устанавливаем драйвер БД
RUN pip install --target=/app/.venv/lib/python3.12/site-packages "psycopg[binary]"

# Точка входа
ENV PATH="/app/.venv/bin:$PATH"
ENTRYPOINT ["python", "-m", "user_backend"]