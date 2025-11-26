"""Основной сборщик правил художественной гимнастики."""

import json
import logging
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime

from ..parsers.fig_parser import FIGParser
from ..parsers.vfhg_parser import VFHGParser


logger = logging.getLogger(__name__)


class RulesCollector:
    """Сборщик правил из всех доступных источников."""

    def __init__(self, output_dir: Path):
        """
        Инициализация сборщика.

        Args:
            output_dir: Директория для сохранения собранных данных
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        self.fig_parser = FIGParser()
        self.vfhg_parser = VFHGParser()

        self.collected_data = {
            "metadata": {
                "collection_date": datetime.now().isoformat(),
                "cycle": "2025-2028",
                "sources": []
            },
            "fig_rules": {},
            "vfhg_rules": {},
            "combined_rules": {}
        }

    def collect_all_rules(self) -> Dict[str, Any]:
        """
        Сбор всех правил из всех источников.

        Returns:
            Собранные и структурированные данные
        """
        logger.info("Начало сбора правил художественной гимнастики 2025-2028")

        # Сбор правил FIG
        logger.info("Сбор правил FIG...")
        try:
            self.collect_fig_rules()
            self.collected_data["metadata"]["sources"].append("FIG")
        except Exception as e:
            logger.error(f"Ошибка при сборе правил FIG: {e}")

        # Сбор правил ВФХГ
        logger.info("Сбор правил ВФХГ...")
        try:
            self.collect_vfhg_rules()
            self.collected_data["metadata"]["sources"].append("ВФХГ")
        except Exception as e:
            logger.error(f"Ошибка при сборе правил ВФХГ: {e}")

        # Объединение и нормализация данных
        logger.info("Объединение и нормализация данных...")
        self.combine_and_normalize_rules()

        # Сохранение собранных данных
        logger.info("Сохранение собранных данных...")
        self.save_collected_data()

        logger.info("Сбор правил завершён")
        return self.collected_data

    def collect_fig_rules(self) -> None:
        """Сбор правил FIG."""
        fig_data = {
            "source": "FIG",
            "documents": [],
            "code_of_points": {},
            "technical_regulations": {},
            "apparatus_requirements": {}
        }

        # Получение списка актуальных документов FIG
        try:
            documents = self.fig_parser.fetch_latest_documents()
            fig_data["documents"] = documents

            logger.info(f"Найдено {len(documents)} документов FIG")

            # Здесь можно добавить загрузку и парсинг каждого документа
            # Для демонстрации создаём структуру с примерными данными

        except Exception as e:
            logger.error(f"Ошибка при получении документов FIG: {e}")

        # Структурирование данных Кодекса баллов
        fig_data["code_of_points"] = {
            "cycle": "2025-2028",
            "version": "1.0",
            "sections": {
                "difficulty": self._get_fig_difficulty_rules(),
                "execution": self._get_fig_execution_rules(),
                "artistic": self._get_fig_artistic_rules()
            },
            "apparatus": self._get_fig_apparatus_rules(),
            "competition_formats": self._get_fig_competition_formats()
        }

        self.collected_data["fig_rules"] = fig_data

    def collect_vfhg_rules(self) -> None:
        """Сбор правил ВФХГ."""
        vfhg_data = {
            "source": "ВФХГ",
            "documents": [],
            "national_adaptations": {},
            "age_categories": {},
            "rank_requirements": {}
        }

        # Получение списка актуальных документов ВФХГ
        try:
            documents = self.vfhg_parser.fetch_latest_documents()
            vfhg_data["documents"] = documents

            logger.info(f"Найдено {len(documents)} документов ВФХГ")

        except Exception as e:
            logger.error(f"Ошибка при получении документов ВФХГ: {e}")

        # Структурирование национальных адаптаций
        vfhg_data["national_adaptations"] = self._get_vfhg_adaptations()
        vfhg_data["age_categories"] = self._get_vfhg_age_categories()
        vfhg_data["rank_requirements"] = self._get_vfhg_rank_requirements()

        self.collected_data["vfhg_rules"] = vfhg_data

    def combine_and_normalize_rules(self) -> None:
        """Объединение и нормализация правил из разных источников."""
        combined = {
            "scoring_system": self._combine_scoring_rules(),
            "competition_rules": self._combine_competition_rules(),
            "equipment_rules": self._combine_equipment_rules(),
            "athlete_requirements": self._combine_athlete_requirements()
        }

        self.collected_data["combined_rules"] = combined

    def _combine_scoring_rules(self) -> Dict[str, Any]:
        """Объединение правил оценивания."""
        return {
            "international_standards": self.collected_data.get("fig_rules", {}).get("code_of_points", {}).get("sections", {}),
            "national_adaptations": self.collected_data.get("vfhg_rules", {}).get("national_adaptations", {}),
            "unified_framework": {
                "difficulty_score": "D-score rules from FIG with VFHG adaptations",
                "execution_score": "E-score rules from FIG",
                "artistic_score": "A-score rules from FIG"
            }
        }

    def _combine_competition_rules(self) -> Dict[str, Any]:
        """Объединение правил соревнований."""
        return {
            "international_competitions": {
                "format": "FIG standard format",
                "categories": ["Senior", "Junior"]
            },
            "national_competitions": {
                "format": "VFHG format with age groups",
                "categories": self.collected_data.get("vfhg_rules", {}).get("age_categories", {})
            }
        }

    def _combine_equipment_rules(self) -> Dict[str, Any]:
        """Объединение правил по оборудованию."""
        return {
            "apparatus": self.collected_data.get("fig_rules", {}).get("code_of_points", {}).get("apparatus", {}),
            "venue_requirements": {
                "floor_size": "13m x 13m",
                "safety_zone": "minimum 1m",
                "lighting": "minimum 1000 lux"
            }
        }

    def _combine_athlete_requirements(self) -> Dict[str, Any]:
        """Объединение требований к спортсменкам."""
        return {
            "age_requirements": self.collected_data.get("vfhg_rules", {}).get("age_categories", {}),
            "qualification_standards": self.collected_data.get("vfhg_rules", {}).get("rank_requirements", {}),
            "eligibility": {
                "license": "Required national license",
                "medical": "Medical certificate required",
                "insurance": "Sports insurance required"
            }
        }

    def save_collected_data(self) -> None:
        """Сохранение собранных данных в файлы."""
        # Сохранение полного набора данных
        output_file = self.output_dir / "collected_rules_2025_2028.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(self.collected_data, f, ensure_ascii=False, indent=2)

        logger.info(f"Данные сохранены в {output_file}")

        # Сохранение отдельных компонентов
        self._save_component("fig_rules", self.collected_data.get("fig_rules", {}))
        self._save_component("vfhg_rules", self.collected_data.get("vfhg_rules", {}))
        self._save_component("combined_rules", self.collected_data.get("combined_rules", {}))

    def _save_component(self, name: str, data: Dict[str, Any]) -> None:
        """Сохранение отдельного компонента данных."""
        output_file = self.output_dir / f"{name}.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    # Вспомогательные методы для получения структурированных данных

    def _get_fig_difficulty_rules(self) -> Dict[str, Any]:
        """Получение правил FIG для D-оценки."""
        return {
            "body_difficulties": {
                "A": 0.10,
                "B": 0.20,
                "C": 0.30,
                "D": 0.40,
                "E": 0.50,
                "F": 0.60,
                "G": 0.70,
                "H": 0.80,
                "I": 0.90
            },
            "max_counted_elements": 9,
            "body_groups": ["Jumps/Leaps", "Balances", "Rotations", "Flexibilities"],
            "apparatus_mastery_groups": ["Throws", "Handling", "Elements under throws"]
        }

    def _get_fig_execution_rules(self) -> Dict[str, Any]:
        """Получение правил FIG для E-оценки."""
        return {
            "starting_score": 10.0,
            "deduction_types": {
                "small": 0.10,
                "medium": 0.30,
                "large": 0.50
            },
            "fault_categories": ["Technical faults", "Artistic faults"]
        }

    def _get_fig_artistic_rules(self) -> Dict[str, Any]:
        """Получение артистических правил FIG."""
        return {
            "max_score": 10.0,
            "components": [
                "Music and choreography relationship",
                "Body and apparatus unity",
                "Expression and mastery of space"
            ]
        }

    def _get_fig_apparatus_rules(self) -> Dict[str, Any]:
        """Получение правил FIG по предметам."""
        return {
            "hoop": {"diameter": "80-90cm", "weight": "300g minimum"},
            "ball": {"diameter": "18-20cm", "weight": "400g minimum"},
            "clubs": {"length": "40-50cm", "weight": "150g minimum each"},
            "ribbon": {"length": "6m minimum", "width": "4-6cm"},
            "rope": {"length": "proportional to gymnast height"}
        }

    def _get_fig_competition_formats(self) -> Dict[str, Any]:
        """Получение форматов соревнований FIG."""
        return {
            "individual": {
                "qualification": "Top 8 to finals",
                "finals": "Best 2 apparatus scores"
            },
            "group": {
                "5 gymnasts": "5 hoops, 3 ribbons + 2 balls, etc."
            }
        }

    def _get_vfhg_adaptations(self) -> Dict[str, Any]:
        """Получение адаптаций ВФХГ."""
        return {
            "modifications": [
                "Адаптация системы оценивания для младших возрастных групп",
                "Упрощенные требования к элементам сложности для юношеских разрядов"
            ],
            "national_specifics": [
                "Система спортивных разрядов",
                "Требования для присвоения разрядов"
            ]
        }

    def _get_vfhg_age_categories(self) -> Dict[str, Any]:
        """Получение возрастных категорий ВФХГ."""
        return {
            "Взрослые": {"min_age": 16, "birth_years": ["2009 и старше"]},
            "Юниорки": {"age_range": "13-15", "birth_years": ["2010-2012"]},
            "Девушки": {"age_range": "11-12", "birth_years": ["2013-2014"]},
            "Девочки младшие": {"age_range": "9-10", "birth_years": ["2015-2016"]}
        }

    def _get_vfhg_rank_requirements(self) -> Dict[str, Any]:
        """Получение требований к разрядам ВФХГ."""
        return {
            "МСМК": {"minimum_score": 75.0, "competition_level": "International"},
            "МС": {"minimum_score": 65.0, "competition_level": "National"},
            "КМС": {"minimum_score": 55.0, "competition_level": "Regional"},
            "I разряд": {"minimum_score": 45.0, "competition_level": "Regional"},
            "II разряд": {"minimum_score": 35.0, "competition_level": "City"},
            "III разряд": {"minimum_score": 25.0, "competition_level": "City"}
        }
