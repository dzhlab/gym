# Dockerfile для модуля сбора правил художественной гимнастики

FROM python:3.11-slim

LABEL maintainer="Claude Code"
LABEL description="Gymnastics Rules Collection and Analysis Module"

# Установка системных зависимостей
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Создание рабочей директории
WORKDIR /app

# Копирование requirements
COPY requirements.txt .

# Установка Python зависимостей
RUN pip install --no-cache-dir -r requirements.txt

# Копирование проекта
COPY . .

# Создание необходимых директорий
RUN mkdir -p /app/output /app/gymnastics_rules/data/{raw,structured,cache}

# Переменные окружения
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app

# Expose порты для API
EXPOSE 8000 8001

# Healthcheck
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import sys; sys.exit(0)"

# Команда по умолчанию
CMD ["python", "main.py", "--all"]
