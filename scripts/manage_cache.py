"""Утилита для управления кэшем."""

import argparse
from pathlib import Path
from gymnastics_rules.utils.cache import CacheManager


def main():
    """Главная функция утилиты кэша."""
    parser = argparse.ArgumentParser(description="Управление кэшем парсеров")
    parser.add_argument('command', choices=['stats', 'clear', 'clear-old'],
                       help='Команда для выполнения')
    parser.add_argument('--cache-dir', default='./gymnastics_rules/data/cache',
                       help='Директория кэша')
    parser.add_argument('--hours', type=int, default=24,
                       help='Часы для команды clear-old')

    args = parser.parse_args()

    cache_dir = Path(args.cache_dir)
    cache_manager = CacheManager(cache_dir)

    if args.command == 'stats':
        stats = cache_manager.get_stats()
        print("Статистика кэша:")
        print(f"  Директория: {stats['cache_dir']}")
        print(f"  Всего файлов: {stats['total_files']}")
        print(f"  Валидных: {stats['valid_files']}")
        print(f"  Устаревших: {stats['expired_files']}")
        print(f"  Размер: {stats['total_size_mb']} MB")

    elif args.command == 'clear':
        cache_manager.clear()
        print("Кэш полностью очищен")

    elif args.command == 'clear-old':
        cache_manager.clear(older_than_hours=args.hours)
        print(f"Удалены файлы старше {args.hours} часов")


if __name__ == "__main__":
    main()
