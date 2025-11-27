Быстрый старт
=============

Этот раздел поможет вам быстро начать работу с модулем.

Установка
---------

1. Клонирование репозитория::

    git clone <repository-url>
    cd gym

2. Установка зависимостей::

    pip install -r requirements.txt

Базовое использование
--------------------

Сбор всех правил
~~~~~~~~~~~~~~~~

.. code-block:: python

    from pathlib import Path
    from gymnastics_rules.collectors.rules_collector import RulesCollector

    # Создание коллектора
    collector = RulesCollector(output_dir=Path("./output"))

    # Сбор правил
    data = collector.collect_all_rules()

    print(f"Собрано источников: {data['metadata']['sources']}")

Генерация технического задания
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

    from gymnastics_rules.generators.tz_generator import TechnicalSpecificationGenerator

    # Создание генератора
    generator = TechnicalSpecificationGenerator(
        rules_data=data,
        output_dir=Path("./output")
    )

    # Генерация ТЗ
    tz_text = generator.generate_full_specification()
    print(f"ТЗ сгенерировано: {len(tz_text)} символов")

Работа со схемами
~~~~~~~~~~~~~~~~~

.. code-block:: python

    from gymnastics_rules.schemas.scoring import DifficultyElement

    # Создание элемента сложности
    element = DifficultyElement(
        id="elem-001",
        name="Split Jump",
        code="A.101",
        value=0.30,
        description="Jump with 180° split",
        body_group="Jumps/Leaps",
        requirements=["180° split", "Vertical take-off"],
        penalties=[]
    )

    print(element.model_dump_json(indent=2))

Использование API
~~~~~~~~~~~~~~~~~

Запуск сервера::

    uvicorn api.main:app --reload --port 8000

Примеры запросов::

    # Получение правил FIG
    curl http://localhost:8000/api/rules/fig

    # Поиск по правилам
    curl "http://localhost:8000/api/rules/search?q=difficulty&source=fig"

    # Экспорт в JSON
    curl http://localhost:8000/api/export/json/full > rules.json

Запуск тестов
-------------

Запуск всех тестов::

    pytest tests/ -v

С покрытием кода::

    pytest tests/ --cov=gymnastics_rules --cov-report=html

Следующие шаги
--------------

* Изучите :doc:`installation` для детальной установки
* Прочитайте :doc:`api_usage` для работы с API
* Посмотрите примеры в директории ``examples/``
