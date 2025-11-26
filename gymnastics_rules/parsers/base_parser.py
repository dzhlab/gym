"""Базовый класс для парсеров документов."""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class BaseParser(ABC):
    """Базовый класс для всех парсеров."""

    def __init__(self, source_name: str):
        """
        Инициализация парсера.

        Args:
            source_name: Название источника данных
        """
        self.source_name = source_name
        self.logger = logging.getLogger(f"{__name__}.{self.__class__.__name__}")

    @abstractmethod
    def parse(self, content: Any) -> Dict[str, Any]:
        """
        Парсинг контента документа.

        Args:
            content: Контент для парсинга

        Returns:
            Структурированные данные
        """
        pass

    @abstractmethod
    def extract_metadata(self, content: Any) -> Dict[str, Any]:
        """
        Извлечение метаданных документа.

        Args:
            content: Контент документа

        Returns:
            Метаданные
        """
        pass

    def validate_content(self, content: Any) -> bool:
        """
        Проверка валидности контента.

        Args:
            content: Контент для проверки

        Returns:
            True если контент валиден
        """
        return content is not None

    def normalize_text(self, text: str) -> str:
        """
        Нормализация текста.

        Args:
            text: Исходный текст

        Returns:
            Нормализованный текст
        """
        if not text:
            return ""

        # Удаление лишних пробелов
        text = " ".join(text.split())
        # Удаление специальных символов
        text = text.strip()

        return text

    def extract_sections(self, content: Any, markers: List[str]) -> Dict[str, str]:
        """
        Извлечение секций документа по маркерам.

        Args:
            content: Контент документа
            markers: Список маркеров секций

        Returns:
            Словарь секций
        """
        sections = {}
        # Базовая реализация - переопределяется в наследниках
        return sections
