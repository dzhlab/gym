# Руководство по установке

## Требования

- Python 3.11 или выше
- pip (обычно поставляется с Python)

## Установка

### 1. Клонирование репозитория

```bash
git clone <repository-url>
cd gym
```

### 2. Создание виртуального окружения (рекомендуется)

```bash
python -m venv venv
source venv/bin/activate  # На Linux/macOS
# или
venv\Scripts\activate  # На Windows
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск модуля

### Сбор правил и генерация ТЗ

```bash
python main.py --all
```

### Запуск API сервера

```bash
uvicorn api.main:app --reload --port 8000
```

API будет доступен по адресу: http://localhost:8000
Документация API: http://localhost:8000/api/docs

### Запуск тестов

```bash
pytest tests/ -v
```

### Запуск примеров

```bash
python examples/example_01_basic_usage.py
python examples/example_02_schemas.py
```

### Работа с Jupyter notebooks

```bash
jupyter notebook notebooks/demo_notebook.ipynb
```

## Веб-интерфейс

Откройте файл `web/index.html` в браузере (требуется запущенный API сервер).

## Структура проекта

```
gym/
├── gymnastics_rules/      # Основной модуль
├── api/                   # REST API
├── web/                   # Веб-интерфейс
├── tests/                 # Тесты
├── examples/              # Примеры использования
├── notebooks/             # Jupyter notebooks
├── output/                # Результаты работы
└── main.py                # Главный скрипт
```

## Устранение неполадок

### Проблемы с установкой зависимостей

Если возникают проблемы с установкой, попробуйте:

```bash
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

### Проблемы с импортом модулей

Убедитесь, что вы находитесь в корневой директории проекта:

```bash
cd /path/to/gym
python main.py
```

## Дополнительная информация

- Документация: README.md
- Примеры: examples/
- API документация: http://localhost:8000/api/docs (после запуска API)
