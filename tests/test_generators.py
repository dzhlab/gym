"""Тесты для генераторов."""

import pytest
from pathlib import Path
from gymnastics_rules.generators.tz_generator import TechnicalSpecificationGenerator


class TestTechnicalSpecificationGenerator:
    """Тесты для генератора технического задания."""

    @pytest.fixture
    def sample_rules_data(self):
        """Примерные данные о правилах."""
        return {
            "metadata": {
                "collection_date": "2025-11-26",
                "cycle": "2025-2028",
                "sources": ["FIG", "ВФХГ"]
            },
            "fig_rules": {
                "documents": [],
                "code_of_points": {
                    "sections": {}
                }
            },
            "vfhg_rules": {
                "documents": [],
                "age_categories": {
                    "Взрослые": {"min_age": 16}
                },
                "rank_requirements": {
                    "МСМК": {"minimum_score": 75.0}
                }
            },
            "combined_rules": {
                "scoring_system": {},
                "competition_rules": {},
                "equipment_rules": {},
                "athlete_requirements": {}
            }
        }

    @pytest.fixture
    def temp_output_dir(self, tmp_path):
        """Временная директория для вывода."""
        return tmp_path / "output"

    @pytest.fixture
    def generator(self, sample_rules_data, temp_output_dir):
        """Создание генератора."""
        return TechnicalSpecificationGenerator(
            rules_data=sample_rules_data,
            output_dir=temp_output_dir
        )

    def test_generator_initialization(self, generator, sample_rules_data, temp_output_dir):
        """Тест инициализации генератора."""
        assert generator.rules_data == sample_rules_data
        assert generator.output_dir == temp_output_dir
        assert temp_output_dir.exists()

    def test_generate_header(self, generator):
        """Тест генерации заголовка."""
        header = generator._generate_header()

        assert "ТЕХНИЧЕСКОЕ ЗАДАНИЕ" in header
        assert "2025-2028" in header
        assert "Версия:" in header

    def test_generate_introduction(self, generator):
        """Тест генерации введения."""
        intro = generator._generate_introduction()

        assert "ВВЕДЕНИЕ" in intro
        assert "FIG" in intro
        assert "ВФХГ" in intro

    def test_generate_purpose_and_scope(self, generator):
        """Тест генерации раздела о целях."""
        purpose = generator._generate_purpose_and_scope()

        assert "ЦЕЛИ И ЗАДАЧИ" in purpose
        assert "Управление соревнованиями" in purpose
        assert "Автоматизация судейства" in purpose

    def test_generate_full_specification(self, generator, temp_output_dir):
        """Тест генерации полного ТЗ."""
        tz_text = generator.generate_full_specification()

        # Проверка содержимого
        assert "ТЕХНИЧЕСКОЕ ЗАДАНИЕ" in tz_text
        assert "ВВЕДЕНИЕ" in tz_text
        assert "ФУНКЦИОНАЛЬНЫЕ ТРЕБОВАНИЯ" in tz_text
        assert len(tz_text) > 1000  # ТЗ должно быть достаточно большим

        # Проверка создания файла
        tz_file = temp_output_dir / "technical_specification.md"
        assert tz_file.exists()

    def test_generate_summary_report(self, generator, temp_output_dir):
        """Тест генерации отчета."""
        report = generator.generate_summary_report()

        assert "ОТЧЕТ О СБОРЕ ПРАВИЛ" in report
        assert "2025-2028" in report
        assert "FIG" in report

        # Проверка создания файла
        report_file = temp_output_dir / "collection_report.md"
        assert report_file.exists()
