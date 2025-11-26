"""Схемы для требований к оборудованию и инвентарю."""

from typing import List, Optional, Dict
from pydantic import BaseModel, Field
from .base import BaseRule, ApparatusType


class ApparatusSpecification(BaseModel):
    """Спецификация предмета."""
    apparatus_type: ApparatusType = Field(..., description="Тип предмета")
    material: str = Field(..., description="Материал")
    weight_min: float = Field(..., description="Минимальный вес (г)")
    weight_max: float = Field(..., description="Максимальный вес (г)")
    dimensions: Dict[str, str] = Field(..., description="Размеры")
    color_requirements: List[str] = Field(..., description="Требования к цвету")
    certification: Optional[str] = Field(None, description="Сертификация")
    manufacturer_requirements: List[str] = Field(default_factory=list, description="Требования к производителю")


class VenueRequirements(BaseModel):
    """Требования к площадке."""
    floor_dimensions: Dict[str, float] = Field(..., description="Размеры ковра (м)")
    floor_material: str = Field(..., description="Материал покрытия")
    safety_zone: Dict[str, float] = Field(..., description="Зоны безопасности (м)")
    lighting: Dict[str, str] = Field(..., description="Требования к освещению")
    temperature: Dict[str, float] = Field(..., description="Температурный режим (°C)")
    acoustics: Dict[str, str] = Field(..., description="Акустические требования")


class UniformRequirements(BaseModel):
    """Требования к форме гимнасток."""
    leotard_specifications: Dict[str, str] = Field(..., description="Спецификации купальника")
    forbidden_elements: List[str] = Field(..., description="Запрещенные элементы")
    permitted_decorations: List[str] = Field(..., description="Разрешенные украшения")
    shoes_requirements: Dict[str, str] = Field(..., description="Требования к обуви")
    hair_makeup: Dict[str, str] = Field(..., description="Прическа и макияж")


class EquipmentRules(BaseRule):
    """Правила по оборудованию и инвентарю."""
    apparatus_specifications: List[ApparatusSpecification] = Field(..., description="Спецификации предметов")
    venue_requirements: VenueRequirements = Field(..., description="Требования к площадке")
    uniform_requirements: UniformRequirements = Field(..., description="Требования к форме")

    safety_requirements: List[str] = Field(..., description="Требования безопасности")
    inspection_procedure: Dict[str, str] = Field(..., description="Процедура проверки")
    reserve_apparatus: Dict[str, int] = Field(..., description="Запасные предметы")
