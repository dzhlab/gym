"""Тесты для схем данных."""

import pytest
from datetime import datetime
from pydantic import ValidationError

from gymnastics_rules.schemas.base import (
    BaseRule, RuleSource, AgeCategory, ProgramType,
    ApparatusType, DocumentType
)
from gymnastics_rules.schemas.scoring import (
    DifficultyElement, DifficultyScore, ExecutionScore, ScoringSystem
)


class TestBaseSchemas:
    """Тесты для базовых схем."""

    def test_rule_source_enum(self):
        """Тест enum источников правил."""
        assert RuleSource.FIG == "FIG"
        assert RuleSource.VFHG == "ВФХГ"
        assert RuleSource.WORLD_CUP == "World Cup"

    def test_age_category_enum(self):
        """Тест enum возрастных категорий."""
        assert AgeCategory.SENIOR == "Senior"
        assert AgeCategory.JUNIOR == "Junior"
        assert AgeCategory.YOUTH == "Youth"

    def test_apparatus_type_enum(self):
        """Тест enum типов предметов."""
        assert ApparatusType.HOOP == "Hoop"
        assert ApparatusType.BALL == "Ball"
        assert ApparatusType.RIBBON == "Ribbon"

    def test_base_rule_creation(self):
        """Тест создания базового правила."""
        rule = BaseRule(
            id="test-1",
            title="Test Rule",
            description="Test Description",
            source=RuleSource.FIG,
            document_type=DocumentType.CODE_OF_POINTS,
            version="1.0",
            valid_from=datetime(2025, 1, 1),
            cycle="2025-2028"
        )

        assert rule.id == "test-1"
        assert rule.title == "Test Rule"
        assert rule.source == "FIG"
        assert rule.cycle == "2025-2028"

    def test_base_rule_validation_error(self):
        """Тест ошибки валидации базового правила."""
        with pytest.raises(ValidationError):
            BaseRule(
                id="test-1",
                # Отсутствуют обязательные поля
            )


class TestScoringSchemas:
    """Тесты для схем оценивания."""

    def test_difficulty_element_creation(self):
        """Тест создания элемента сложности."""
        element = DifficultyElement(
            id="elem-1",
            name="Forward Split Jump",
            code="A.1",
            value=0.30,
            description="Jump with forward split",
            body_group="Jumps/Leaps"
        )

        assert element.id == "elem-1"
        assert element.value == 0.30
        assert element.code == "A.1"

    def test_difficulty_element_negative_value(self):
        """Тест элемента с отрицательной стоимостью."""
        with pytest.raises(ValidationError):
            DifficultyElement(
                id="elem-1",
                name="Test",
                code="A.1",
                value=-0.10,  # Отрицательное значение
                description="Test"
            )

    def test_difficulty_score_creation(self):
        """Тест создания D-оценки."""
        d_score = DifficultyScore(
            max_elements=9,
            body_difficulty={"A": 0.10, "B": 0.20, "C": 0.30},
            apparatus_difficulty={"throws": 0.40},
            dance_steps={"step_1": 0.20}
        )

        assert d_score.max_elements == 9
        assert d_score.body_difficulty["A"] == 0.10

    def test_execution_score_creation(self):
        """Тест создания E-оценки."""
        e_score = ExecutionScore(
            starting_score=10.0,
            technical_deductions={"small": 0.10, "medium": 0.30},
            artistic_deductions={"small": 0.10},
            deduction_ranges={"small": (0.10, 0.20)}
        )

        assert e_score.starting_score == 10.0
        assert e_score.technical_deductions["small"] == 0.10

    def test_scoring_system_creation(self):
        """Тест создания системы оценивания."""
        scoring = ScoringSystem(
            id="scoring-1",
            title="Senior Individual Scoring",
            description="Scoring system for senior individual",
            source=RuleSource.FIG,
            document_type=DocumentType.CODE_OF_POINTS,
            version="1.0",
            valid_from=datetime(2025, 1, 1),
            age_category=AgeCategory.SENIOR,
            program_type=ProgramType.INDIVIDUAL,
            difficulty_score=DifficultyScore(
                max_elements=9,
                body_difficulty={"A": 0.10},
                apparatus_difficulty={},
                dance_steps={}
            ),
            execution_score=ExecutionScore(
                starting_score=10.0,
                technical_deductions={},
                artistic_deductions={},
                deduction_ranges={}
            ),
            final_score_calculation="D + E"
        )

        assert scoring.age_category == "Senior"
        assert scoring.program_type == "Individual"
        assert scoring.difficulty_score.max_elements == 9
