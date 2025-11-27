"""Роутер для работы со схемами данных."""

from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
from pydantic import BaseModel

from gymnastics_rules.schemas.base import RuleSource, AgeCategory, ProgramType, ApparatusType, DocumentType
from gymnastics_rules.schemas.scoring import DifficultyElement, DifficultyScore, ExecutionScore
from gymnastics_rules.schemas.competition import CompetitionFormat, RoutineRequirements

router = APIRouter()


@router.get("/")
async def get_available_schemas():
    """Получить список доступных схем."""
    return {
        "schemas": {
            "base": ["RuleSource", "AgeCategory", "ProgramType", "ApparatusType", "DocumentType"],
            "scoring": ["DifficultyElement", "DifficultyScore", "ExecutionScore", "ScoringSystem"],
            "competition": ["CompetitionFormat", "RoutineRequirements", "CompetitionRules"],
            "equipment": ["ApparatusSpecification", "VenueRequirements", "EquipmentRules"],
            "athlete": ["EligibilityRequirements", "QualificationStandards", "AthleteRules"]
        }
    }


@router.get("/enums")
async def get_enums():
    """Получить все enum значения."""
    return {
        "RuleSource": {member.name: member.value for member in RuleSource},
        "AgeCategory": {member.name: member.value for member in AgeCategory},
        "ProgramType": {member.name: member.value for member in ProgramType},
        "ApparatusType": {member.name: member.value for member in ApparatusType},
        "DocumentType": {member.name: member.value for member in DocumentType}
    }


@router.get("/enums/sources")
async def get_rule_sources():
    """Получить источники правил."""
    return {
        "sources": [{"name": member.name, "value": member.value} for member in RuleSource]
    }


@router.get("/enums/age-categories")
async def get_age_categories():
    """Получить возрастные категории."""
    return {
        "categories": [{"name": member.name, "value": member.value} for member in AgeCategory]
    }


@router.get("/enums/program-types")
async def get_program_types():
    """Получить типы программ."""
    return {
        "types": [{"name": member.name, "value": member.value} for member in ProgramType]
    }


@router.get("/enums/apparatus-types")
async def get_apparatus_types():
    """Получить типы предметов."""
    return {
        "apparatus": [{"name": member.name, "value": member.value} for member in ApparatusType]
    }


@router.get("/difficulty-element/schema")
async def get_difficulty_element_schema():
    """Получить JSON схему для DifficultyElement."""
    return DifficultyElement.model_json_schema()


@router.get("/difficulty-score/schema")
async def get_difficulty_score_schema():
    """Получить JSON схему для DifficultyScore."""
    return DifficultyScore.model_json_schema()


@router.get("/execution-score/schema")
async def get_execution_score_schema():
    """Получить JSON схему для ExecutionScore."""
    return ExecutionScore.model_json_schema()


@router.post("/difficulty-element/validate")
async def validate_difficulty_element(element: DifficultyElement):
    """Валидация элемента сложности."""
    return {
        "valid": True,
        "element": element.model_dump()
    }


@router.get("/difficulty-element/example")
async def get_difficulty_element_example():
    """Получить пример элемента сложности."""
    example = DifficultyElement(
        id="example-001",
        name="Split Jump",
        code="A.101",
        value=0.30,
        description="Jump with 180° split",
        body_group="Jumps/Leaps",
        requirements=["180° split", "Vertical take-off", "Good landing"],
        penalties=["Insufficient split: -0.10", "Poor landing: -0.10"]
    )
    return example.model_dump()
