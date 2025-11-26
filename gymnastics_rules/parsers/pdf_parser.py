"""Парсер для PDF документов."""

import re
from typing import Dict, Any, List, Optional
from pathlib import Path
import PyPDF2
from .base_parser import BaseParser


class PDFParser(BaseParser):
    """Парсер для PDF файлов с правилами гимнастики."""

    def __init__(self, source_name: str = "PDF"):
        super().__init__(source_name)

    def parse_file(self, file_path: Path) -> Dict[str, Any]:
        """
        Парсинг PDF файла.

        Args:
            file_path: Путь к PDF файлу

        Returns:
            Структурированные данные из PDF
        """
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)

                # Извлечение текста из всех страниц
                full_text = ""
                for page in pdf_reader.pages:
                    full_text += page.extract_text() + "\n"

                # Извлечение метаданных
                metadata = self.extract_metadata(pdf_reader)

                # Парсинг контента
                parsed_content = self.parse(full_text)

                return {
                    "metadata": metadata,
                    "content": parsed_content,
                    "raw_text": full_text,
                    "num_pages": len(pdf_reader.pages)
                }

        except Exception as e:
            self.logger.error(f"Ошибка при парсинге PDF {file_path}: {e}")
            raise

    def parse(self, content: str) -> Dict[str, Any]:
        """
        Парсинг текстового контента PDF.

        Args:
            content: Текст из PDF

        Returns:
            Структурированные данные
        """
        sections = self._extract_sections(content)
        tables = self._extract_tables(content)
        rules = self._extract_rules(content)

        return {
            "sections": sections,
            "tables": tables,
            "rules": rules
        }

    def extract_metadata(self, pdf_reader: Any) -> Dict[str, Any]:
        """
        Извлечение метаданных PDF.

        Args:
            pdf_reader: Объект PdfReader

        Returns:
            Метаданные документа
        """
        metadata = {}

        if pdf_reader.metadata:
            metadata = {
                "title": pdf_reader.metadata.get("/Title", ""),
                "author": pdf_reader.metadata.get("/Author", ""),
                "subject": pdf_reader.metadata.get("/Subject", ""),
                "creator": pdf_reader.metadata.get("/Creator", ""),
                "producer": pdf_reader.metadata.get("/Producer", ""),
                "creation_date": pdf_reader.metadata.get("/CreationDate", ""),
                "modification_date": pdf_reader.metadata.get("/ModDate", "")
            }

        return metadata

    def _extract_sections(self, content: str) -> Dict[str, str]:
        """
        Извлечение основных секций документа.

        Args:
            content: Текст документа

        Returns:
            Словарь секций
        """
        sections = {}

        # Паттерны для поиска секций
        section_patterns = [
            r"(?:SECTION|CHAPTER|PART)\s+(\d+)[:\s]+([^\n]+)",
            r"(?:Раздел|Глава)\s+(\d+)[:\s]+([^\n]+)",
            r"^(\d+\.\s+)([A-ZА-Я][^\n]+)"
        ]

        for pattern in section_patterns:
            matches = re.finditer(pattern, content, re.MULTILINE | re.IGNORECASE)
            for match in matches:
                section_num = match.group(1).strip()
                section_title = match.group(2).strip()
                sections[section_num] = section_title

        return sections

    def _extract_tables(self, content: str) -> List[Dict[str, Any]]:
        """
        Извлечение таблиц из текста.

        Args:
            content: Текст документа

        Returns:
            Список таблиц
        """
        tables = []

        # Простое определение таблиц по количеству выровненных пробелов
        lines = content.split('\n')
        current_table = []

        for line in lines:
            # Проверка на табличную структуру (несколько колонок через пробелы)
            if len(line.split()) >= 3 and '  ' in line:
                current_table.append(line.strip())
            elif current_table:
                if len(current_table) >= 2:  # Минимум 2 строки для таблицы
                    tables.append({"rows": current_table})
                current_table = []

        return tables

    def _extract_rules(self, content: str) -> List[Dict[str, str]]:
        """
        Извлечение правил и пунктов.

        Args:
            content: Текст документа

        Returns:
            Список правил
        """
        rules = []

        # Паттерны для пунктов правил
        rule_patterns = [
            r"(\d+\.\d+\.\d+)\s+([^\n]+)",
            r"(\d+\.\d+)\s+([^\n]+)",
            r"([A-Z]\.\d+)\s+([^\n]+)"
        ]

        for pattern in rule_patterns:
            matches = re.finditer(pattern, content, re.MULTILINE)
            for match in matches:
                rule_id = match.group(1).strip()
                rule_text = match.group(2).strip()
                rules.append({
                    "id": rule_id,
                    "text": rule_text
                })

        return rules
