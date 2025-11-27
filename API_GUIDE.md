# Руководство по API

## Обзор

REST API предоставляет программный доступ к структурированным данным о правилах художественной гимнастики 2025-2028.

**Base URL**: `http://localhost:8000/api`

## Запуск API сервера

```bash
uvicorn api.main:app --reload --port 8000
```

## Основные эндпоинты

### Информация

#### GET /
Корневой эндпоинт

**Ответ**:
```json
{
  "message": "Gymnastics Rules API",
  "version": "1.0.0",
  "cycle": "2025-2028",
  "documentation": "/api/docs"
}
```

#### GET /api/health
Проверка состояния API

#### GET /api/info
Информация об API

### Правила

#### GET /api/rules
Получить обзор всех правил

#### GET /api/rules/fig
Получить правила FIG

#### GET /api/rules/fig/difficulty
Получить правила оценки сложности FIG

#### GET /api/rules/fig/execution
Получить правила оценки исполнения FIG

#### GET /api/rules/fig/apparatus
Получить правила по предметам FIG

#### GET /api/rules/vfhg
Получить правила ВФХГ

#### GET /api/rules/vfhg/age-categories
Получить возрастные категории ВФХГ

#### GET /api/rules/vfhg/ranks
Получить требования к спортивным разрядам ВФХГ

#### GET /api/rules/combined/scoring
Получить объединенную систему оценивания

#### GET /api/rules/search?q={query}&source={source}
Поиск по правилам

**Параметры**:
- `q` (обязательный): поисковый запрос (минимум 2 символа)
- `source` (опциональный): источник (fig, vfhg, combined)

**Пример запроса**:
```bash
curl "http://localhost:8000/api/rules/search?q=difficulty&source=fig"
```

### Схемы данных

#### GET /api/schemas
Получить список доступных схем

#### GET /api/schemas/enums
Получить все enum значения

#### GET /api/schemas/difficulty-element/schema
Получить JSON схему для DifficultyElement

#### GET /api/schemas/difficulty-element/example
Получить пример элемента сложности

#### POST /api/schemas/difficulty-element/validate
Валидация элемента сложности

**Тело запроса** (application/json):
```json
{
  "id": "elem-001",
  "name": "Split Jump",
  "code": "A.101",
  "value": 0.30,
  "description": "Jump with split",
  "body_group": "Jumps/Leaps",
  "requirements": ["180° split"],
  "penalties": []
}
```

### Экспорт

#### GET /api/export/formats
Получить доступные форматы экспорта

#### GET /api/export/json/full
Экспорт всех данных в JSON

#### GET /api/export/json/fig
Экспорт правил FIG в JSON

#### GET /api/export/json/vfhg
Экспорт правил ВФХГ в JSON

#### GET /api/export/markdown/technical-specification
Экспорт технического задания в Markdown

#### GET /api/export/csv/difficulty-values
Экспорт стоимости элементов в CSV

## Примеры использования

### Python

```python
import requests

# Получение правил FIG
response = requests.get("http://localhost:8000/api/rules/fig")
fig_rules = response.json()
print(fig_rules)

# Поиск по правилам
response = requests.get(
    "http://localhost:8000/api/rules/search",
    params={"q": "difficulty", "source": "fig"}
)
search_results = response.json()
print(f"Найдено результатов: {search_results['total_results']}")
```

### JavaScript

```javascript
// Получение возрастных категорий
fetch('http://localhost:8000/api/rules/vfhg/age-categories')
  .then(response => response.json())
  .then(data => console.log(data))
  .catch(error => console.error('Error:', error));

// Поиск
fetch('http://localhost:8000/api/rules/search?q=балл&source=vfhg')
  .then(response => response.json())
  .then(data => console.log(`Найдено: ${data.total_results}`))
  .catch(error => console.error('Error:', error));
```

### cURL

```bash
# Получение метаданных
curl http://localhost:8000/api/rules/metadata

# Получение системы оценивания
curl http://localhost:8000/api/rules/combined/scoring

# Экспорт в JSON
curl http://localhost:8000/api/export/json/full > rules.json
```

## Интерактивная документация

После запуска сервера доступны интерактивные документации:

- **Swagger UI**: http://localhost:8000/api/docs
- **ReDoc**: http://localhost:8000/api/redoc

## Коды ответов

- `200 OK`: Успешный запрос
- `404 Not Found`: Ресурс не найден
- `500 Internal Server Error`: Внутренняя ошибка сервера

## CORS

API поддерживает CORS и доступен для запросов с любых origin.

## Ограничения

- Результаты поиска ограничены 50 записями
- Максимальная длина поискового запроса: не ограничена
- Минимальная длина поискового запроса: 2 символа

## Разработка

Для разработки API используйте режим reload:

```bash
uvicorn api.main:app --reload --port 8000 --log-level debug
```

## Поддержка

- Issues: GitHub Issues
- Email: [support contact]
