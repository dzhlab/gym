"""Схемы для правил соревнований."""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from .base import BaseRule, AgeCategory, ProgramType


class CompetitionFormat(BaseModel):
    """Формат соревнований."""
    name: str = Field(..., description="Название формата")
    rounds: List[str] = Field(..., description="Раунды соревнований")
    qualification_criteria: Dict[str, Any] = Field(..., description="Критерии квалификации")
    number_of_participants: Dict[str, int] = Field(..., description="Количество участников")


class RoutineRequirements(BaseModel):
    """Требования к упражнению."""
    duration_min: float = Field(..., description="Минимальная длительность (сек)")
    duration_max: float = Field(..., description="Максимальная длительность (сек)")
    apparatus_count: int = Field(..., description="Количество предметов", ge=0)
    required_elements: List[str] = Field(..., description="Обязательные элементы")
    forbidden_elements: List[str] = Field(default_factory=list, description="Запрещенные элементы")
    music_requirements: Dict[str, str] = Field(..., description="Требования к музыке")


class JudgingPanel(BaseModel):
    """Судейская бригада."""
    panel_name: str = Field(..., description="Название бригады")
    number_of_judges: int = Field(..., description="Количество судей", gt=0)
    responsibilities: List[str] = Field(..., description="Обязанности")
    scoring_method: str = Field(..., description="Метод оценивания")


class CompetitionRules(BaseRule):
    """Правила соревнований."""
    age_category: AgeCategory = Field(..., description="Возрастная категория")
    program_type: ProgramType = Field(..., description="Тип программы")

    format: CompetitionFormat = Field(..., description="Формат соревнований")
    routine_requirements: RoutineRequirements = Field(..., description="Требования к упражнению")
    judging_panels: List[JudgingPanel] = Field(..., description="Судейские бригады")

    registration_rules: Dict[str, Any] = Field(..., description="Правила регистрации")
    uniform_requirements: Dict[str, str] = Field(..., description="Требования к форме")
    equipment_check: Dict[str, str] = Field(..., description="Проверка оборудования")

    disqualification_rules: List[str] = Field(..., description="Правила дисквалификации")
    appeal_procedure: Dict[str, str] = Field(..., description="Процедура апелляции")
