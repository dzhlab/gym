"""Модели данных для приложения соревнований."""

from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional
from enum import Enum


class CompetitionLevel(str, Enum):
    """Уровень соревнований."""
    INTERNATIONAL = "international"
    NATIONAL = "national"
    REGIONAL = "regional"
    CITY = "city"


class CompetitionStatus(str, Enum):
    """Статус соревнования."""
    SCHEDULED = "scheduled"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class AgeCategory(str, Enum):
    """Возрастная категория."""
    SENIOR = "senior"
    JUNIOR = "junior"
    YOUTH = "youth"
    CHILDREN = "children"


class ApparatusType(str, Enum):
    """Тип предмета."""
    HOOP = "hoop"
    BALL = "ball"
    CLUBS = "clubs"
    RIBBON = "ribbon"
    ROPE = "rope"


class Competition(BaseModel):
    """Модель соревнования."""
    id: str
    name: str
    level: CompetitionLevel
    start_date: datetime
    end_date: Optional[datetime] = None
    location: str
    status: CompetitionStatus = CompetitionStatus.SCHEDULED
    created_at: datetime = Field(default_factory=datetime.now)


class Athlete(BaseModel):
    """Модель спортсменки."""
    id: str
    name: str
    birth_date: datetime
    age_category: AgeCategory
    team: str
    competition_id: str
    rank: Optional[str] = None
    bib_number: Optional[int] = None


class Routine(BaseModel):
    """Модель выступления."""
    id: str
    competition_id: str
    athlete_id: str
    apparatus: ApparatusType
    scheduled_time: datetime
    actual_start_time: Optional[datetime] = None
    duration: Optional[float] = None  # в секундах
    status: str = "scheduled"  # scheduled, in_progress, completed
    final_score: Optional[float] = None
    rank: Optional[int] = None


class Score(BaseModel):
    """Модель оценки."""
    id: str
    routine_id: str
    judge_id: str
    panel_type: str  # D, E, or A
    score: float
    elements: List[str] = Field(default_factory=list)
    deductions: List[str] = Field(default_factory=list)
    timestamp: datetime = Field(default_factory=datetime.now)
    notes: Optional[str] = None


class Judge(BaseModel):
    """Модель судьи."""
    id: str
    name: str
    category: str  # международный, национальный и т.д.
    panel_type: str  # D, E, A
    competition_id: str
    license_number: Optional[str] = None


class Result(BaseModel):
    """Модель результата."""
    athlete_id: str
    athlete_name: str
    team: str
    apparatus: ApparatusType
    d_score: float
    e_score: float
    a_score: Optional[float] = None
    penalties: float = 0.0
    final_score: float
    rank: int
