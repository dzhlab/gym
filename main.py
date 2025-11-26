#!/usr/bin/env python3
"""
Главный скрипт модуля сбора и структурирования правил художественной гимнастики.

Этот модуль автоматически собирает, структурирует и анализирует публичную информацию
о правилах соревнований по художественной гимнастике на олимпийский цикл 2025-2028.

На основе собранных данных генерируется техническое задание для разработки
программного обеспечения для организации и проведения соревнований.
"""

import argparse
import sys
from pathlib import Path

# Добавляем текущую директорию в путь для импортов
sys.path.insert(0, str(Path(__file__).parent))

from gymnastics_rules.collectors.rules_collector import RulesCollector
from gymnastics_rules.generators.tz_generator import TechnicalSpecificationGenerator
from gymnastics_rules.utils.logger import setup_logger
from gymnastics_rules.config.settings import OUTPUT_DIR, STRUCTURED_DATA_DIR


def main():
    """Главная функция."""
    # Парсинг аргументов командной строки
    parser = argparse.ArgumentParser(
        description="Модуль сбора правил художественной гимнастики 2025-2028"
    )
    parser.add_argument(
        '--collect',
        action='store_true',
        help='Собрать данные из источников'
    )
    parser.add_argument(
        '--generate-tz',
        action='store_true',
        help='Сгенерировать техническое задание'
    )
    parser.add_argument(
        '--all',
        action='store_true',
        help='Выполнить все операции (сбор + генерация ТЗ)'
    )
    parser.add_argument(
        '--output-dir',
        type=str,
        default=str(OUTPUT_DIR),
        help='Директория для сохранения результатов'
    )

    args = parser.parse_args()

    # Если не указаны параметры, выполняем всё
    if not (args.collect or args.generate_tz or args.all):
        args.all = True

    # Настройка логирования
    logger = setup_logger()

    logger.info("=" * 80)
    logger.info("МОДУЛЬ СБОРА ПРАВИЛ ХУДОЖЕСТВЕННОЙ ГИМНАСТИКИ 2025-2028")
    logger.info("=" * 80)

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Сбор данных
    collected_data = None
    if args.collect or args.all:
        logger.info("\n" + "=" * 80)
        logger.info("ЭТАП 1: СБОР И СТРУКТУРИРОВАНИЕ ДАННЫХ")
        logger.info("=" * 80 + "\n")

        collector = RulesCollector(output_dir=STRUCTURED_DATA_DIR)
        collected_data = collector.collect_all_rules()

        logger.info("\n✓ Сбор данных завершён успешно")
        logger.info(f"✓ Данные сохранены в: {STRUCTURED_DATA_DIR}")

    # Генерация технического задания
    if args.generate_tz or args.all:
        logger.info("\n" + "=" * 80)
        logger.info("ЭТАП 2: ГЕНЕРАЦИЯ ТЕХНИЧЕСКОГО ЗАДАНИЯ")
        logger.info("=" * 80 + "\n")

        # Если данные не были собраны на этом запуске, загружаем их
        if collected_data is None:
            import json
            data_file = STRUCTURED_DATA_DIR / "collected_rules_2025_2028.json"

            if data_file.exists():
                with open(data_file, 'r', encoding='utf-8') as f:
                    collected_data = json.load(f)
                logger.info(f"✓ Данные загружены из: {data_file}")
            else:
                logger.error("✗ Не найдены собранные данные. Запустите сначала --collect")
                return 1

        # Генерация ТЗ
        generator = TechnicalSpecificationGenerator(
            rules_data=collected_data,
            output_dir=output_dir
        )

        tz_text = generator.generate_full_specification()
        logger.info(f"\n✓ Техническое задание сгенерировано")
        logger.info(f"✓ Размер документа: {len(tz_text)} символов")

        # Генерация отчета
        report = generator.generate_summary_report()
        logger.info(f"✓ Отчет о сборе данных создан")

    logger.info("\n" + "=" * 80)
    logger.info("ЗАВЕРШЕНИЕ РАБОТЫ")
    logger.info("=" * 80)
    logger.info(f"\nВсе файлы сохранены в директории: {output_dir}")
    logger.info("\nСодержимое директории:")
    for file in sorted(output_dir.rglob('*')):
        if file.is_file():
            size = file.stat().st_size
            logger.info(f"  - {file.relative_to(output_dir)} ({size:,} bytes)")

    logger.info("\n" + "=" * 80)
    logger.info("✓ РАБОТА ЗАВЕРШЕНА УСПЕШНО")
    logger.info("=" * 80 + "\n")

    return 0


if __name__ == "__main__":
    sys.exit(main())
