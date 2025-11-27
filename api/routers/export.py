"""Роутер для экспорта данных."""

from fastapi import APIRouter, HTTPException, Response
from fastapi.responses import FileResponse, StreamingResponse
from typing import Optional
from pathlib import Path
import json
import io

router = APIRouter()

DATA_DIR = Path(__file__).parent.parent.parent / "gymnastics_rules" / "data" / "structured"
OUTPUT_DIR = Path(__file__).parent.parent.parent / "output"


@router.get("/formats")
async def get_available_formats():
    """Получить доступные форматы экспорта."""
    return {
        "formats": [
            {"format": "json", "description": "JSON формат"},
            {"format": "markdown", "description": "Markdown документ"},
            {"format": "pdf", "description": "PDF документ (требует дополнительных зависимостей)"}
        ]
    }


@router.get("/json/full")
async def export_full_json():
    """Экспорт всех данных в JSON."""
    try:
        data_file = DATA_DIR / "collected_rules_2025_2028.json"
        if not data_file.exists():
            raise HTTPException(status_code=404, detail="Данные не найдены")

        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        json_str = json.dumps(data, ensure_ascii=False, indent=2)
        return Response(
            content=json_str,
            media_type="application/json",
            headers={"Content-Disposition": "attachment; filename=gymnastics_rules_full.json"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка экспорта: {str(e)}")


@router.get("/json/fig")
async def export_fig_json():
    """Экспорт правил FIG в JSON."""
    try:
        data_file = DATA_DIR / "fig_rules.json"
        if not data_file.exists():
            raise HTTPException(status_code=404, detail="Данные FIG не найдены")

        return FileResponse(
            path=data_file,
            media_type="application/json",
            filename="fig_rules.json"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка экспорта: {str(e)}")


@router.get("/json/vfhg")
async def export_vfhg_json():
    """Экспорт правил ВФХГ в JSON."""
    try:
        data_file = DATA_DIR / "vfhg_rules.json"
        if not data_file.exists():
            raise HTTPException(status_code=404, detail="Данные ВФХГ не найдены")

        return FileResponse(
            path=data_file,
            media_type="application/json",
            filename="vfhg_rules.json"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка экспорта: {str(e)}")


@router.get("/markdown/technical-specification")
async def export_technical_specification():
    """Экспорт технического задания в Markdown."""
    try:
        tz_file = OUTPUT_DIR / "technical_specification.md"
        if not tz_file.exists():
            raise HTTPException(status_code=404, detail="Техническое задание не найдено")

        return FileResponse(
            path=tz_file,
            media_type="text/markdown",
            filename="technical_specification.md"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка экспорта: {str(e)}")


@router.get("/markdown/report")
async def export_collection_report():
    """Экспорт отчета о сборе данных в Markdown."""
    try:
        report_file = OUTPUT_DIR / "collection_report.md"
        if not report_file.exists():
            raise HTTPException(status_code=404, detail="Отчет не найден")

        return FileResponse(
            path=report_file,
            media_type="text/markdown",
            filename="collection_report.md"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка экспорта: {str(e)}")


@router.get("/csv/difficulty-values")
async def export_difficulty_values_csv():
    """Экспорт стоимости элементов сложности в CSV."""
    try:
        # Создание CSV данных
        csv_data = "Letter,Value\n"
        for letter, value in zip(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I'],
                                 [0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90]):
            csv_data += f"{letter},{value}\n"

        return Response(
            content=csv_data,
            media_type="text/csv",
            headers={"Content-Disposition": "attachment; filename=difficulty_values.csv"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка экспорта: {str(e)}")
