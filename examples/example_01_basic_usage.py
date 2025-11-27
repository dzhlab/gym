"""
Пример 1: Базовое использование модуля сбора правил.

Этот пример демонстрирует базовый процесс сбора и структурирования
правил художественной гимнастики.
"""

from pathlib import Path
from gymnastics_rules.collectors.rules_collector import RulesCollector
from gymnastics_rules.generators.tz_generator import TechnicalSpecificationGenerator


def main():
    """Основная функция примера."""
    print("=" * 80)
    print("ПРИМЕР 1: Базовое использование модуля")
    print("=" * 80)

    # Создание директории для результатов
    output_dir = Path("./example_output")
    output_dir.mkdir(exist_ok=True)

    # Шаг 1: Инициализация коллектора
    print("\n1. Инициализация коллектора данных...")
    collector = RulesCollector(output_dir=output_dir / "structured")

    # Шаг 2: Сбор правил
    print("\n2. Сбор правил из источников...")
    collected_data = collector.collect_all_rules()

    print(f"\n   Собрано данных из источников: {collected_data['metadata']['sources']}")
    print(f"   Цикл: {collected_data['metadata']['cycle']}")

    # Шаг 3: Просмотр собранных данных
    print("\n3. Обзор собранных данных:")
    print(f"   - Правила FIG: {len(collected_data.get('fig_rules', {}))} разделов")
    print(f"   - Правила ВФХГ: {len(collected_data.get('vfhg_rules', {}))} разделов")
    print(f"   - Объединенные правила: {len(collected_data.get('combined_rules', {}))} категорий")

    # Шаг 4: Генерация технического задания
    print("\n4. Генерация технического задания...")
    generator = TechnicalSpecificationGenerator(
        rules_data=collected_data,
        output_dir=output_dir
    )

    tz_text = generator.generate_full_specification()
    print(f"   Техническое задание сгенерировано: {len(tz_text)} символов")

    # Шаг 5: Генерация отчета
    print("\n5. Генерация отчета о сборе данных...")
    report = generator.generate_summary_report()
    print(f"   Отчет создан")

    print("\n" + "=" * 80)
    print(f"ЗАВЕРШЕНО! Результаты сохранены в: {output_dir}")
    print("=" * 80)

    # Вывод структуры созданных файлов
    print("\nСозданные файлы:")
    for file in sorted(output_dir.rglob('*')):
        if file.is_file():
            size = file.stat().st_size
            print(f"  - {file.relative_to(output_dir)} ({size:,} bytes)")


if __name__ == "__main__":
    main()
