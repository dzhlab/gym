"""Тесты для коллекторов данных."""

import pytest
import json
from pathlib import Path
from gymnastics_rules.collectors.rules_collector import RulesCollector


class TestRulesCollector:
    """Тесты для сборщика правил."""

    @pytest.fixture
    def temp_output_dir(self, tmp_path):
        """Создание временной директории для вывода."""
        return tmp_path / "output"

    @pytest.fixture
    def collector(self, temp_output_dir):
        """Создание экземпляра коллектора."""
        return RulesCollector(output_dir=temp_output_dir)

    def test_collector_initialization(self, collector, temp_output_dir):
        """Тест инициализации коллектора."""
        assert collector.output_dir == temp_output_dir
        assert temp_output_dir.exists()
        assert "metadata" in collector.collected_data
        assert collector.collected_data["metadata"]["cycle"] == "2025-2028"

    def test_get_fig_difficulty_rules(self, collector):
        """Тест получения правил FIG для D-оценки."""
        rules = collector._get_fig_difficulty_rules()

        assert "body_difficulties" in rules
        assert "A" in rules["body_difficulties"]
        assert rules["body_difficulties"]["A"] == 0.10
        assert rules["max_counted_elements"] == 9

    def test_get_fig_execution_rules(self, collector):
        """Тест получения правил FIG для E-оценки."""
        rules = collector._get_fig_execution_rules()

        assert rules["starting_score"] == 10.0
        assert "deduction_types" in rules
        assert rules["deduction_types"]["small"] == 0.10

    def test_get_vfhg_age_categories(self, collector):
        """Тест получения возрастных категорий ВФХГ."""
        categories = collector._get_vfhg_age_categories()

        assert "Взрослые" in categories
        assert "Юниорки" in categories
        assert categories["Взрослые"]["min_age"] == 16

    def test_get_vfhg_rank_requirements(self, collector):
        """Тест получения требований к разрядам ВФХГ."""
        requirements = collector._get_vfhg_rank_requirements()

        assert "МСМК" in requirements
        assert "МС" in requirements
        assert requirements["МСМК"]["minimum_score"] == 75.0

    def test_save_collected_data(self, collector, temp_output_dir):
        """Тест сохранения собранных данных."""
        collector.collect_all_rules()

        # Проверка создания основного файла
        main_file = temp_output_dir / "collected_rules_2025_2028.json"
        assert main_file.exists()

        # Проверка содержимого
        with open(main_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        assert "metadata" in data
        assert "fig_rules" in data
        assert "vfhg_rules" in data
        assert "combined_rules" in data

    def test_combine_scoring_rules(self, collector):
        """Тест объединения правил оценивания."""
        # Заполнение тестовыми данными
        collector.collected_data["fig_rules"] = {
            "code_of_points": {
                "sections": {"difficulty": {}}
            }
        }
        collector.collected_data["vfhg_rules"] = {
            "national_adaptations": {}
        }

        combined = collector._combine_scoring_rules()

        assert "international_standards" in combined
        assert "national_adaptations" in combined
        assert "unified_framework" in combined
