"""Схемы для системы оценивания."""

from typing import List, Optional, Dict
from pydantic import BaseModel, Field
from .base import BaseRule, AgeCategory, ProgramType, ApparatusType


class DifficultyElement(BaseModel):
    """Элемент сложности."""
    id: str = Field(..., description="Идентификатор элемента")
    name: str = Field(..., description="Название элемента")
    code: str = Field(..., description="Код элемента")
    value: float = Field(..., description="Стоимость элемента", ge=0)
    description: str = Field(..., description="Описание выполнения")
    apparatus: Optional[ApparatusType] = Field(None, description="Предмет")
    body_group: Optional[str] = Field(None, description="Группа телодвижений")
    requirements: List[str] = Field(default_factory=list, description="Требования к выполнению")
    penalties: List[str] = Field(default_factory=list, description="Возможные сбавки")


class DifficultyScore(BaseModel):
    """Оценка за сложность (D-score)."""
    max_elements: int = Field(..., description="Максимальное количество элементов", gt=0)
    body_difficulty: Dict[str, float] = Field(..., description="Сложность телодвижений")
    apparatus_difficulty: Dict[str, float] = Field(..., description="Сложность работы предметом")
    dance_steps: Dict[str, float] = Field(..., description="Хореографические дорожки")
    dynamic_elements_rotation: Optional[Dict[str, float]] = Field(None, description="Вращения и динамические элементы")
    total_max_score: Optional[float] = Field(None, description="Максимальная оценка")


class ExecutionScore(BaseModel):
    """Оценка за исполнение (E-score)."""
    starting_score: float = Field(default=10.0, description="Начальная оценка")
    technical_deductions: Dict[str, float] = Field(..., description="Технические сбавки")
    artistic_deductions: Dict[str, float] = Field(..., description="Артистические сбавки")
    deduction_ranges: Dict[str, tuple] = Field(..., description="Диапазоны сбавок")


class ArtisticScore(BaseModel):
    """Артистическая оценка (A-score)."""
    music_choreography: Dict[str, str] = Field(..., description="Музыка и хореография")
    unity_composition: Dict[str, str] = Field(..., description="Единство и композиция")
    expression: Dict[str, str] = Field(..., description="Выразительность")
    max_score: float = Field(default=10.0, description="Максимальная оценка")


class ScoringSystem(BaseRule):
    """Система оценивания."""
    age_category: AgeCategory = Field(..., description="Возрастная категория")
    program_type: ProgramType = Field(..., description="Тип программы")

    difficulty_score: DifficultyScore = Field(..., description="Правила D-оценки")
    execution_score: ExecutionScore = Field(..., description="Правила E-оценки")
    artistic_score: Optional[ArtisticScore] = Field(None, description="Правила A-оценки")

    final_score_calculation: str = Field(..., description="Формула итоговой оценки")
    elements: List[DifficultyElement] = Field(default_factory=list, description="Список элементов сложности")

    penalties: Dict[str, float] = Field(default_factory=dict, description="Штрафы")
    neutral_deductions: Dict[str, float] = Field(default_factory=dict, description="Нейтральные сбавки")
