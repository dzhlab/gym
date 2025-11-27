"""Роутер для работы с правилами."""

from fastapi import APIRouter, HTTPException, Query
from typing import Dict, Any, List, Optional
from pathlib import Path
import json

router = APIRouter()

# Путь к данным
DATA_DIR = Path(__file__).parent.parent.parent / "gymnastics_rules" / "data" / "structured"


def load_rules_data() -> Dict[str, Any]:
    """Загрузка данных о правилах."""
    try:
        data_file = DATA_DIR / "collected_rules_2025_2028.json"
        if not data_file.exists():
            return {
                "metadata": {"cycle": "2025-2028", "sources": []},
                "fig_rules": {},
                "vfhg_rules": {},
                "combined_rules": {}
            }

        with open(data_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка загрузки данных: {str(e)}")


@router.get("/")
async def get_all_rules():
    """Получить все правила."""
    data = load_rules_data()
    return {
        "metadata": data.get("metadata", {}),
        "sources": ["fig_rules", "vfhg_rules", "combined_rules"]
    }


@router.get("/metadata")
async def get_metadata():
    """Получить метаданные о правилах."""
    data = load_rules_data()
    return data.get("metadata", {})


@router.get("/fig")
async def get_fig_rules():
    """Получить правила FIG."""
    data = load_rules_data()
    return data.get("fig_rules", {})


@router.get("/fig/code-of-points")
async def get_fig_code_of_points():
    """Получить Кодекс баллов FIG."""
    data = load_rules_data()
    fig_rules = data.get("fig_rules", {})
    return fig_rules.get("code_of_points", {})


@router.get("/fig/difficulty")
async def get_fig_difficulty_rules():
    """Получить правила оценки сложности FIG."""
    data = load_rules_data()
    fig_rules = data.get("fig_rules", {})
    code = fig_rules.get("code_of_points", {})
    sections = code.get("sections", {})
    return sections.get("difficulty", {})


@router.get("/fig/execution")
async def get_fig_execution_rules():
    """Получить правила оценки исполнения FIG."""
    data = load_rules_data()
    fig_rules = data.get("fig_rules", {})
    code = fig_rules.get("code_of_points", {})
    sections = code.get("sections", {})
    return sections.get("execution", {})


@router.get("/fig/apparatus")
async def get_fig_apparatus_rules():
    """Получить правила по предметам FIG."""
    data = load_rules_data()
    fig_rules = data.get("fig_rules", {})
    code = fig_rules.get("code_of_points", {})
    return code.get("apparatus", {})


@router.get("/vfhg")
async def get_vfhg_rules():
    """Получить правила ВФХГ."""
    data = load_rules_data()
    return data.get("vfhg_rules", {})


@router.get("/vfhg/age-categories")
async def get_vfhg_age_categories():
    """Получить возрастные категории ВФХГ."""
    data = load_rules_data()
    vfhg_rules = data.get("vfhg_rules", {})
    return vfhg_rules.get("age_categories", {})


@router.get("/vfhg/ranks")
async def get_vfhg_ranks():
    """Получить требования к спортивным разрядам ВФХГ."""
    data = load_rules_data()
    vfhg_rules = data.get("vfhg_rules", {})
    return vfhg_rules.get("rank_requirements", {})


@router.get("/combined")
async def get_combined_rules():
    """Получить объединенные правила."""
    data = load_rules_data()
    return data.get("combined_rules", {})


@router.get("/combined/scoring")
async def get_combined_scoring():
    """Получить объединенную систему оценивания."""
    data = load_rules_data()
    combined = data.get("combined_rules", {})
    return combined.get("scoring_system", {})


@router.get("/combined/competition")
async def get_combined_competition_rules():
    """Получить объединенные правила соревнований."""
    data = load_rules_data()
    combined = data.get("combined_rules", {})
    return combined.get("competition_rules", {})


@router.get("/combined/equipment")
async def get_combined_equipment_rules():
    """Получить объединенные правила по оборудованию."""
    data = load_rules_data()
    combined = data.get("combined_rules", {})
    return combined.get("equipment_rules", {})


@router.get("/search")
async def search_rules(
    q: str = Query(..., min_length=2, description="Поисковый запрос"),
    source: Optional[str] = Query(None, description="Источник: fig, vfhg, combined")
):
    """Поиск по правилам."""
    data = load_rules_data()
    results = []

    def search_in_dict(d: dict, query: str, path: str = ""):
        """Рекурсивный поиск в словаре."""
        for key, value in d.items():
            current_path = f"{path}.{key}" if path else key

            if isinstance(value, str) and query.lower() in value.lower():
                results.append({
                    "path": current_path,
                    "key": key,
                    "value": value[:200] + "..." if len(value) > 200 else value
                })
            elif isinstance(value, dict):
                search_in_dict(value, query, current_path)
            elif isinstance(value, list):
                for i, item in enumerate(value):
                    if isinstance(item, str) and query.lower() in item.lower():
                        results.append({
                            "path": f"{current_path}[{i}]",
                            "key": key,
                            "value": item[:200] + "..." if len(item) > 200 else item
                        })

    # Поиск в выбранном источнике или во всех
    if source == "fig":
        search_in_dict(data.get("fig_rules", {}), q, "fig_rules")
    elif source == "vfhg":
        search_in_dict(data.get("vfhg_rules", {}), q, "vfhg_rules")
    elif source == "combined":
        search_in_dict(data.get("combined_rules", {}), q, "combined_rules")
    else:
        search_in_dict(data, q)

    return {
        "query": q,
        "source": source or "all",
        "total_results": len(results),
        "results": results[:50]  # Ограничение на 50 результатов
    }
