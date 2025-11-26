"""Базовые схемы данных для правил художественной гимнастики."""

from datetime import datetime
from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class RuleSource(str, Enum):
    """Источники правил."""
    FIG = "FIG"
    VFHG = "ВФХГ"
    WORLD_CUP = "World Cup"
    GRAND_PRIX = "Grand Prix"
    EUROPEAN_CHAMPIONSHIP = "European Championship"
    WORLD_CHAMPIONSHIP = "World Championship"
    OTHER = "Other"


class AgeCategory(str, Enum):
    """Возрастные категории."""
    SENIOR = "Senior"
    JUNIOR = "Junior"
    YOUTH = "Youth"
    CHILDREN = "Children"


class ProgramType(str, Enum):
    """Типы программ."""
    INDIVIDUAL = "Individual"
    GROUP = "Group"


class ApparatusType(str, Enum):
    """Типы предметов."""
    HOOP = "Hoop"
    BALL = "Ball"
    CLUBS = "Clubs"
    RIBBON = "Ribbon"
    ROPE = "Rope"
    FREE = "Free"


class DocumentType(str, Enum):
    """Типы документов."""
    CODE_OF_POINTS = "Code of Points"
    TECHNICAL_REGULATIONS = "Technical Regulations"
    COMPETITION_RULES = "Competition Rules"
    JUDGING_GUIDELINES = "Judging Guidelines"
    EQUIPMENT_REQUIREMENTS = "Equipment Requirements"
    VENUE_REQUIREMENTS = "Venue Requirements"


class BaseRule(BaseModel):
    """Базовая модель для правила."""
    id: str = Field(..., description="Уникальный идентификатор правила")
    title: str = Field(..., description="Название правила")
    description: str = Field(..., description="Описание правила")
    source: RuleSource = Field(..., description="Источник правила")
    document_type: DocumentType = Field(..., description="Тип документа")
    version: str = Field(..., description="Версия правила")
    valid_from: datetime = Field(..., description="Дата начала действия")
    valid_to: Optional[datetime] = Field(None, description="Дата окончания действия")
    cycle: str = Field(default="2025-2028", description="Олимпийский цикл")
    language: str = Field(default="en", description="Язык документа")
    url: Optional[str] = Field(None, description="URL источника")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Дополнительные метаданные")

    class Config:
        use_enum_values = True
