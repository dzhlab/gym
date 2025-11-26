"""Схемы для требований к спортсменкам."""

from typing import List, Optional, Dict
from datetime import date
from pydantic import BaseModel, Field
from .base import BaseRule, AgeCategory, ProgramType


class EligibilityRequirements(BaseModel):
    """Требования к допуску."""
    min_age: int = Field(..., description="Минимальный возраст", ge=0)
    max_age: Optional[int] = Field(None, description="Максимальный возраст")
    age_calculation_date: str = Field(..., description="Дата расчета возраста")
    license_requirements: List[str] = Field(..., description="Требования к лицензии")
    medical_requirements: List[str] = Field(..., description="Медицинские требования")
    insurance_requirements: List[str] = Field(..., description="Страхование")


class QualificationStandards(BaseModel):
    """Квалификационные стандарты."""
    minimum_score: Optional[float] = Field(None, description="Минимальный балл")
    ranking_requirements: Optional[int] = Field(None, description="Требования к рейтингу")
    previous_competition_results: List[str] = Field(default_factory=list, description="Результаты предыдущих соревнований")
    national_selection_criteria: List[str] = Field(..., description="Критерии национального отбора")


class GroupComposition(BaseModel):
    """Состав группы."""
    number_of_athletes: int = Field(..., description="Количество спортсменок", gt=0)
    reserve_athletes: int = Field(..., description="Количество запасных", ge=0)
    age_requirements: Dict[str, int] = Field(..., description="Возрастные требования")
    substitution_rules: List[str] = Field(..., description="Правила замен")


class AthleteRules(BaseRule):
    """Правила для спортсменок."""
    age_category: AgeCategory = Field(..., description="Возрастная категория")
    program_type: ProgramType = Field(..., description="Тип программы")

    eligibility: EligibilityRequirements = Field(..., description="Требования к допуску")
    qualification: QualificationStandards = Field(..., description="Квалификационные стандарты")
    group_composition: Optional[GroupComposition] = Field(None, description="Состав группы (для групповых упражнений)")

    conduct_rules: List[str] = Field(..., description="Правила поведения")
    doping_control: Dict[str, str] = Field(..., description="Антидопинговый контроль")
    rights_obligations: Dict[str, List[str]] = Field(..., description="Права и обязанности")
