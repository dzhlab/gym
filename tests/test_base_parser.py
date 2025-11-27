"""Тесты для базового парсера."""

import pytest
from gymnastics_rules.parsers.base_parser import BaseParser


class ConcreteParser(BaseParser):
    """Конкретная реализация BaseParser для тестирования."""

    def parse(self, content):
        return {"parsed": True, "content": content}

    def extract_metadata(self, content):
        return {"source": self.source_name}


class TestBaseParser:
    """Тесты для BaseParser."""

    def test_initialization(self):
        """Тест инициализации парсера."""
        parser = ConcreteParser("TestSource")
        assert parser.source_name == "TestSource"

    def test_validate_content_with_valid_data(self):
        """Тест валидации контента с валидными данными."""
        parser = ConcreteParser("TestSource")
        assert parser.validate_content("some content") is True
        assert parser.validate_content({"key": "value"}) is True

    def test_validate_content_with_none(self):
        """Тест валидации контента с None."""
        parser = ConcreteParser("TestSource")
        assert parser.validate_content(None) is False

    def test_normalize_text(self):
        """Тест нормализации текста."""
        parser = ConcreteParser("TestSource")

        # Удаление лишних пробелов
        assert parser.normalize_text("  multiple   spaces  ") == "multiple spaces"

        # Пустая строка
        assert parser.normalize_text("") == ""

        # None
        assert parser.normalize_text(None) == ""

    def test_parse_method(self):
        """Тест метода parse."""
        parser = ConcreteParser("TestSource")
        result = parser.parse("test content")

        assert result["parsed"] is True
        assert result["content"] == "test content"

    def test_extract_metadata_method(self):
        """Тест метода extract_metadata."""
        parser = ConcreteParser("TestSource")
        metadata = parser.extract_metadata("test content")

        assert metadata["source"] == "TestSource"
