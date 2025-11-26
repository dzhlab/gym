"""Парсер для документов FIG (Международная федерация гимнастики)."""

import re
from typing import Dict, Any, List, Optional
from datetime import datetime
from .pdf_parser import PDFParser
from .web_parser import WebParser


class FIGParser:
    """Парсер для документов FIG по художественной гимнастике."""

    FIG_BASE_URL = "https://www.gymnastics.sport"
    FIG_RG_URL = f"{FIG_BASE_URL}/site/pages/disciplines/cat-detail.php?category=14"

    def __init__(self):
        """Инициализация парсера FIG."""
        self.pdf_parser = PDFParser("FIG")
        self.web_parser = WebParser("FIG")

    def parse_code_of_points(self, file_path_or_url: str) -> Dict[str, Any]:
        """
        Парсинг Кодекса баллов FIG.

        Args:
            file_path_or_url: Путь к файлу или URL

        Returns:
            Структурированные данные Кодекса баллов
        """
        # Определение типа источника
        if file_path_or_url.startswith('http'):
            # Если URL, сначала загружаем
            import requests
            from pathlib import Path

            response = requests.get(file_path_or_url)
            temp_file = Path('/tmp/fig_code_of_points.pdf')
            temp_file.write_bytes(response.content)
            file_path_or_url = temp_file

        # Парсинг PDF
        parsed_data = self.pdf_parser.parse_file(file_path_or_url)

        # Структурирование данных специфично для FIG
        structured = self._structure_code_of_points(parsed_data)

        return structured

    def _structure_code_of_points(self, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Структурирование данных Кодекса баллов.

        Args:
            parsed_data: Данные из PDF парсера

        Returns:
            Структурированные данные
        """
        content = parsed_data.get('content', {})
        raw_text = parsed_data.get('raw_text', '')

        # Извлечение основных секций
        difficulty_rules = self._extract_difficulty_rules(raw_text)
        execution_rules = self._extract_execution_rules(raw_text)
        artistic_rules = self._extract_artistic_rules(raw_text)
        apparatus_requirements = self._extract_apparatus_requirements(raw_text)

        return {
            "source": "FIG",
            "document_type": "Code of Points",
            "cycle": "2025-2028",
            "metadata": parsed_data.get('metadata', {}),
            "difficulty_rules": difficulty_rules,
            "execution_rules": execution_rules,
            "artistic_rules": artistic_rules,
            "apparatus_requirements": apparatus_requirements,
            "sections": content.get('sections', {}),
            "rules": content.get('rules', [])
        }

    def _extract_difficulty_rules(self, text: str) -> Dict[str, Any]:
        """
        Извлечение правил оценки сложности (D-score).

        Args:
            text: Текст документа

        Returns:
            Правила D-оценки
        """
        difficulty_rules = {
            "body_difficulties": {},
            "apparatus_difficulties": {},
            "dance_steps": {},
            "dynamic_elements": {}
        }

        # Поиск секции D-score
        d_score_pattern = r"(?:D-?SCORE|DIFFICULTY SCORE|ОЦЕНКА СЛОЖНОСТИ)(.*?)(?:E-?SCORE|EXECUTION|$)"
        match = re.search(d_score_pattern, text, re.IGNORECASE | re.DOTALL)

        if match:
            d_score_text = match.group(1)

            # Извлечение значений сложности
            value_pattern = r"([A-Z])\s*(?:=|:)\s*([0-9.]+)"
            values = re.findall(value_pattern, d_score_text)

            for letter, value in values:
                difficulty_rules["body_difficulties"][letter] = float(value)

        return difficulty_rules

    def _extract_execution_rules(self, text: str) -> Dict[str, Any]:
        """
        Извлечение правил оценки исполнения (E-score).

        Args:
            text: Текст документа

        Returns:
            Правила E-оценки
        """
        execution_rules = {
            "starting_score": 10.0,
            "deductions": {},
            "fault_categories": {}
        }

        # Поиск секции E-score
        e_score_pattern = r"(?:E-?SCORE|EXECUTION SCORE|ОЦЕНКА ИСПОЛНЕНИЯ)(.*?)(?:A-?SCORE|ARTISTIC|$)"
        match = re.search(e_score_pattern, text, re.IGNORECASE | re.DOTALL)

        if match:
            e_score_text = match.group(1)

            # Извлечение сбавок
            deduction_pattern = r"([0-9.]+)\s*(?:point|pt|очко)"
            deductions = re.findall(deduction_pattern, e_score_text)

            # Категории ошибок
            fault_pattern = r"(Small|Medium|Large|Grave|Малая|Средняя|Большая|Грубая)\s*(?:fault|error|ошибка)"
            faults = re.findall(fault_pattern, e_score_text, re.IGNORECASE)

            execution_rules["fault_categories"] = list(set(faults))

        return execution_rules

    def _extract_artistic_rules(self, text: str) -> Dict[str, Any]:
        """
        Извлечение артистических правил (A-score).

        Args:
            text: Текст документа

        Returns:
            Правила A-оценки
        """
        artistic_rules = {
            "max_score": 10.0,
            "components": {},
            "requirements": []
        }

        # Поиск секции A-score (если есть)
        a_score_pattern = r"(?:A-?SCORE|ARTISTIC SCORE|АРТИСТИЧЕСКАЯ ОЦЕНКА)(.*?)(?:SECTION|CHAPTER|$)"
        match = re.search(a_score_pattern, text, re.IGNORECASE | re.DOTALL)

        if match:
            a_score_text = match.group(1)

            # Извлечение компонентов
            components = [
                "Music and choreography",
                "Unity and composition",
                "Expression and mastery"
            ]

            for component in components:
                if component.lower() in a_score_text.lower():
                    artistic_rules["components"][component] = {}

        return artistic_rules

    def _extract_apparatus_requirements(self, text: str) -> Dict[str, Any]:
        """
        Извлечение требований к предметам.

        Args:
            text: Текст документа

        Returns:
            Требования к предметам
        """
        apparatus_requirements = {
            "hoop": {},
            "ball": {},
            "clubs": {},
            "ribbon": {},
            "rope": {}
        }

        # Поиск секции с требованиями к предметам
        apparatus_pattern = r"(?:APPARATUS|ПРЕДМЕТ)[^\n]*(.*?)(?:SECTION|CHAPTER|$)"
        matches = re.finditer(apparatus_pattern, text, re.IGNORECASE | re.DOTALL)

        for match in matches:
            apparatus_text = match.group(1)

            # Извлечение параметров (вес, размер и т.д.)
            weight_pattern = r"(?:weight|вес)[:\s]*([0-9.]+)\s*(?:g|гр|gram)"
            diameter_pattern = r"(?:diameter|диаметр)[:\s]*([0-9.]+)\s*(?:cm|см)"

            weights = re.findall(weight_pattern, apparatus_text, re.IGNORECASE)
            diameters = re.findall(diameter_pattern, apparatus_text, re.IGNORECASE)

            # Сохранение найденных параметров
            if weights or diameters:
                for apparatus in apparatus_requirements.keys():
                    if apparatus in apparatus_text.lower():
                        apparatus_requirements[apparatus] = {
                            "weights": weights,
                            "diameters": diameters
                        }

        return apparatus_requirements

    def fetch_latest_documents(self) -> List[Dict[str, str]]:
        """
        Получение списка последних документов FIG.

        Returns:
            Список документов с URL
        """
        try:
            result = self.web_parser.fetch_and_parse(self.FIG_RG_URL)
            documents = result.get('content', {}).get('documents', [])

            # Фильтрация документов для цикла 2025-2028
            filtered_docs = []
            for doc in documents:
                if any(year in doc.get('text', '') for year in ['2025', '2026', '2027', '2028']):
                    filtered_docs.append(doc)

            return filtered_docs

        except Exception as e:
            print(f"Ошибка при получении списка документов FIG: {e}")
            return []
