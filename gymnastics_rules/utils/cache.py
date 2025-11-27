"""Система кэширования для парсеров."""

import json
import hashlib
from pathlib import Path
from datetime import datetime, timedelta
from typing import Any, Optional, Dict
import logging

logger = logging.getLogger(__name__)


class CacheManager:
    """Менеджер кэша для парсеров."""

    def __init__(self, cache_dir: Path, ttl_hours: int = 24):
        """
        Инициализация менеджера кэша.

        Args:
            cache_dir: Директория для хранения кэша
            ttl_hours: Время жизни кэша в часах
        """
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.ttl = timedelta(hours=ttl_hours)

    def _get_cache_key(self, url: str, params: Optional[Dict] = None) -> str:
        """
        Генерация ключа кэша.

        Args:
            url: URL источника
            params: Дополнительные параметры

        Returns:
            MD5 хэш ключа
        """
        key_data = f"{url}:{json.dumps(params or {}, sort_keys=True)}"
        return hashlib.md5(key_data.encode()).hexdigest()

    def _get_cache_file(self, cache_key: str) -> Path:
        """Получение пути к файлу кэша."""
        return self.cache_dir / f"{cache_key}.json"

    def get(self, url: str, params: Optional[Dict] = None) -> Optional[Any]:
        """
        Получение данных из кэша.

        Args:
            url: URL источника
            params: Дополнительные параметры

        Returns:
            Данные из кэша или None
        """
        cache_key = self._get_cache_key(url, params)
        cache_file = self._get_cache_file(cache_key)

        if not cache_file.exists():
            logger.debug(f"Cache miss for {url}")
            return None

        try:
            with open(cache_file, 'r', encoding='utf-8') as f:
                cached_data = json.load(f)

            # Проверка времени жизни
            cached_time = datetime.fromisoformat(cached_data['timestamp'])
            if datetime.now() - cached_time > self.ttl:
                logger.debug(f"Cache expired for {url}")
                cache_file.unlink()
                return None

            logger.debug(f"Cache hit for {url}")
            return cached_data['data']

        except Exception as e:
            logger.error(f"Error reading cache for {url}: {e}")
            return None

    def set(self, url: str, data: Any, params: Optional[Dict] = None):
        """
        Сохранение данных в кэш.

        Args:
            url: URL источника
            data: Данные для кэширования
            params: Дополнительные параметры
        """
        cache_key = self._get_cache_key(url, params)
        cache_file = self._get_cache_file(cache_key)

        try:
            cached_data = {
                'url': url,
                'params': params,
                'timestamp': datetime.now().isoformat(),
                'data': data
            }

            with open(cache_file, 'w', encoding='utf-8') as f:
                json.dump(cached_data, f, ensure_ascii=False, indent=2)

            logger.debug(f"Cached data for {url}")

        except Exception as e:
            logger.error(f"Error writing cache for {url}: {e}")

    def clear(self, older_than_hours: Optional[int] = None):
        """
        Очистка кэша.

        Args:
            older_than_hours: Удалить только файлы старше N часов
        """
        count = 0
        for cache_file in self.cache_dir.glob("*.json"):
            try:
                if older_than_hours:
                    with open(cache_file, 'r', encoding='utf-8') as f:
                        cached_data = json.load(f)
                    cached_time = datetime.fromisoformat(cached_data['timestamp'])
                    if datetime.now() - cached_time < timedelta(hours=older_than_hours):
                        continue

                cache_file.unlink()
                count += 1

            except Exception as e:
                logger.error(f"Error clearing cache file {cache_file}: {e}")

        logger.info(f"Cleared {count} cache files")

    def get_stats(self) -> Dict[str, Any]:
        """
        Получение статистики кэша.

        Returns:
            Статистика кэша
        """
        cache_files = list(self.cache_dir.glob("*.json"))
        total_size = sum(f.stat().st_size for f in cache_files)

        valid_count = 0
        expired_count = 0

        for cache_file in cache_files:
            try:
                with open(cache_file, 'r', encoding='utf-8') as f:
                    cached_data = json.load(f)
                cached_time = datetime.fromisoformat(cached_data['timestamp'])

                if datetime.now() - cached_time > self.ttl:
                    expired_count += 1
                else:
                    valid_count += 1

            except Exception:
                expired_count += 1

        return {
            'total_files': len(cache_files),
            'valid_files': valid_count,
            'expired_files': expired_count,
            'total_size_bytes': total_size,
            'total_size_mb': round(total_size / (1024 * 1024), 2),
            'cache_dir': str(self.cache_dir)
        }


class CachedWebParser:
    """Веб-парсер с поддержкой кэширования."""

    def __init__(self, cache_dir: Path, ttl_hours: int = 24):
        """
        Инициализация парсера с кэшем.

        Args:
            cache_dir: Директория для кэша
            ttl_hours: Время жизни кэша
        """
        from ..parsers.web_parser import WebParser

        self.parser = WebParser()
        self.cache = CacheManager(cache_dir, ttl_hours)

    def fetch_and_parse(self, url: str, use_cache: bool = True) -> Dict[str, Any]:
        """
        Загрузка и парсинг с кэшированием.

        Args:
            url: URL для загрузки
            use_cache: Использовать кэш

        Returns:
            Распарсенные данные
        """
        # Проверка кэша
        if use_cache:
            cached_data = self.cache.get(url)
            if cached_data is not None:
                return cached_data

        # Загрузка и парсинг
        data = self.parser.fetch_and_parse(url)

        # Сохранение в кэш
        if use_cache and data:
            self.cache.set(url, data)

        return data

    def clear_cache(self, older_than_hours: Optional[int] = None):
        """Очистка кэша."""
        self.cache.clear(older_than_hours)

    def get_cache_stats(self) -> Dict[str, Any]:
        """Статистика кэша."""
        return self.cache.get_stats()
