"""Парсер для документов ВФХГ (Всероссийская федерация художественной гимнастики)."""

import re
from typing import Dict, Any, List, Optional
from datetime import datetime
from .pdf_parser import PDFParser
from .web_parser import WebParser


class VFHGParser:
    """Парсер для документов ВФХГ."""

    VFHG_BASE_URL = "https://www.vfrsportgym.ru"
    VFHG_DOCS_URL = f"{VFHG_BASE_URL}/dokumenty"

    def __init__(self):
        """Инициализация парсера ВФХГ."""
        self.pdf_parser = PDFParser("ВФХГ")
        self.web_parser = WebParser("ВФХГ")

    def parse_national_regulations(self, file_path_or_url: str) -> Dict[str, Any]:
        """
        Парсинг национальных регламентов ВФХГ.

        Args:
            file_path_or_url: Путь к файлу или URL

        Returns:
            Структурированные данные регламентов
        """
        # Определение типа источника
        if file_path_or_url.startswith('http'):
            import requests
            from pathlib import Path

            response = requests.get(file_path_or_url)
            temp_file = Path('/tmp/vfhg_regulations.pdf')
            temp_file.write_bytes(response.content)
            file_path_or_url = temp_file

        # Парсинг PDF
        parsed_data = self.pdf_parser.parse_file(file_path_or_url)

        # Структурирование данных специфично для ВФХГ
        structured = self._structure_national_regulations(parsed_data)

        return structured

    def _structure_national_regulations(self, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Структурирование национальных регламентов.

        Args:
            parsed_data: Данные из PDF парсера

        Returns:
            Структурированные данные
        """
        content = parsed_data.get('content', {})
        raw_text = parsed_data.get('raw_text', '')

        # Извлечение специфичных для России разделов
        age_categories = self._extract_age_categories(raw_text)
        rank_requirements = self._extract_rank_requirements(raw_text)
        competition_calendar = self._extract_competition_calendar(raw_text)
        scoring_adaptations = self._extract_scoring_adaptations(raw_text)

        return {
            "source": "ВФХГ",
            "document_type": "National Regulations",
            "cycle": "2025-2028",
            "metadata": parsed_data.get('metadata', {}),
            "age_categories": age_categories,
            "rank_requirements": rank_requirements,
            "competition_calendar": competition_calendar,
            "scoring_adaptations": scoring_adaptations,
            "sections": content.get('sections', {}),
            "rules": content.get('rules', [])
        }

    def _extract_age_categories(self, text: str) -> Dict[str, Any]:
        """
        Извлечение возрастных категорий.

        Args:
            text: Текст документа

        Returns:
            Возрастные категории
        """
        age_categories = {}

        # Поиск возрастных категорий
        category_pattern = r"(Взрослые|Юниоры|Девушки|Девочки|Младшие)\s*(?:категория)?\s*[:\-]?\s*(\d{4})\s*(?:г\.р\.|года рождения)"
        matches = re.finditer(category_pattern, text, re.IGNORECASE)

        for match in matches:
            category = match.group(1)
            birth_year = match.group(2)
            age_categories[category] = {
                "birth_year": birth_year,
                "description": f"{category} ({birth_year} г.р.)"
            }

        # Также ищем диапазоны возрастов
        age_range_pattern = r"(Взрослые|Юниоры|Девушки|Девочки)\s*[:\-]?\s*(\d+)\s*[-–]\s*(\d+)\s*(?:лет|года)"
        matches = re.finditer(age_range_pattern, text, re.IGNORECASE)

        for match in matches:
            category = match.group(1)
            age_min = match.group(2)
            age_max = match.group(3)

            if category in age_categories:
                age_categories[category]["age_range"] = f"{age_min}-{age_max}"
            else:
                age_categories[category] = {
                    "age_range": f"{age_min}-{age_max}"
                }

        return age_categories

    def _extract_rank_requirements(self, text: str) -> Dict[str, Any]:
        """
        Извлечение требований к спортивным разрядам.

        Args:
            text: Текст документа

        Returns:
            Требования к разрядам
        """
        rank_requirements = {
            "МСМК": {},  # Мастер спорта международного класса
            "МС": {},    # Мастер спорта
            "КМС": {},   # Кандидат в мастера спорта
            "I разряд": {},
            "II разряд": {},
            "III разряд": {},
            "I юношеский": {},
            "II юношеский": {},
            "III юношеский": {}
        }

        # Поиск требований к разрядам
        rank_pattern = r"(МСМК|МС|КМС|I\s+разряд|II\s+разряд|III\s+разряд|I\s+юношеский|II\s+юношеский|III\s+юношеский)\s*[:\-]?\s*([0-9.]+)\s*(?:балл|очк)"
        matches = re.finditer(rank_pattern, text, re.IGNORECASE)

        for match in matches:
            rank = match.group(1).strip()
            score = match.group(2)

            if rank in rank_requirements:
                rank_requirements[rank] = {
                    "minimum_score": float(score)
                }

        return rank_requirements

    def _extract_competition_calendar(self, text: str) -> List[Dict[str, Any]]:
        """
        Извлечение календаря соревнований.

        Args:
            text: Текст документа

        Returns:
            Календарь соревнований
        """
        competitions = []

        # Поиск упоминаний соревнований
        competition_pattern = r"(Чемпионат|Первенство|Кубок)\s+(России|РФ|Москвы|области)\s+(?:по\s+художественной\s+гимнастике)?"
        matches = re.finditer(competition_pattern, text, re.IGNORECASE)

        for match in matches:
            competition_type = match.group(1)
            location = match.group(2)

            competitions.append({
                "type": competition_type,
                "level": location,
                "description": f"{competition_type} {location}"
            })

        return competitions

    def _extract_scoring_adaptations(self, text: str) -> Dict[str, Any]:
        """
        Извлечение адаптаций системы оценивания для России.

        Args:
            text: Текст документа

        Returns:
            Адаптации оценивания
        """
        adaptations = {
            "modifications": [],
            "additional_requirements": [],
            "national_specifics": []
        }

        # Поиск упоминаний об адаптациях/модификациях
        adaptation_keywords = [
            "адаптация",
            "модификация",
            "национальная особенность",
            "дополнительное требование",
            "отличие от FIG"
        ]

        for keyword in adaptation_keywords:
            pattern = rf"{keyword}[:\s]+(.*?)(?:\n\n|\Z)"
            matches = re.finditer(pattern, text, re.IGNORECASE | re.DOTALL)

            for match in matches:
                adaptation_text = match.group(1).strip()
                if adaptation_text:
                    adaptations["modifications"].append(adaptation_text)

        return adaptations

    def fetch_latest_documents(self) -> List[Dict[str, str]]:
        """
        Получение списка последних документов ВФХГ.

        Returns:
            Список документов с URL
        """
        try:
            result = self.web_parser.fetch_and_parse(self.VFHG_DOCS_URL)
            documents = result.get('content', {}).get('documents', [])

            # Фильтрация документов для цикла 2025-2028
            filtered_docs = []
            for doc in documents:
                text = doc.get('text', '')
                if any(year in text for year in ['2025', '2026', '2027', '2028']):
                    filtered_docs.append(doc)
                # Также берём общие регламенты
                elif any(keyword in text.lower() for keyword in ['регламент', 'положение', 'правила']):
                    filtered_docs.append(doc)

            return filtered_docs

        except Exception as e:
            print(f"Ошибка при получении списка документов ВФХГ: {e}")
            return []

    def parse_judging_guidelines(self, text: str) -> Dict[str, Any]:
        """
        Парсинг методических указаний для судей.

        Args:
            text: Текст документа

        Returns:
            Методические указания
        """
        guidelines = {
            "general_instructions": [],
            "specific_deductions": {},
            "examples": [],
            "clarifications": []
        }

        # Извлечение общих инструкций
        instruction_pattern = r"(?:Инструкция|Указание|Рекомендация)\s*\d*[:\s]+(.*?)(?:\n\n|\Z)"
        matches = re.finditer(instruction_pattern, text, re.IGNORECASE | re.DOTALL)

        for match in matches:
            instruction = match.group(1).strip()
            if instruction:
                guidelines["general_instructions"].append(instruction)

        # Извлечение примеров
        example_pattern = r"(?:Пример|Например)[:\s]+(.*?)(?:\n\n|\Z)"
        matches = re.finditer(example_pattern, text, re.IGNORECASE | re.DOTALL)

        for match in matches:
            example = match.group(1).strip()
            if example:
                guidelines["examples"].append(example)

        return guidelines
