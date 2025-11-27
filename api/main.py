"""
REST API для доступа к правилам художественной гимнастики.

Этот модуль предоставляет HTTP API для получения структурированных данных
о правилах художественной гимнастики.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pathlib import Path
import json
from typing import Dict, Any, List, Optional

from .routers import rules, schemas, export

# Создание приложения FastAPI
app = FastAPI(
    title="Gymnastics Rules API",
    description="API для доступа к правилам художественной гимнастики 2025-2028",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключение роутеров
app.include_router(rules.router, prefix="/api/rules", tags=["rules"])
app.include_router(schemas.router, prefix="/api/schemas", tags=["schemas"])
app.include_router(export.router, prefix="/api/export", tags=["export"])


@app.get("/")
async def root():
    """Корневой эндпоинт."""
    return {
        "message": "Gymnastics Rules API",
        "version": "1.0.0",
        "cycle": "2025-2028",
        "documentation": "/api/docs"
    }


@app.get("/api/health")
async def health_check():
    """Проверка состояния API."""
    return {
        "status": "healthy",
        "service": "gymnastics-rules-api"
    }


@app.get("/api/info")
async def api_info():
    """Информация об API."""
    return {
        "title": "Gymnastics Rules API",
        "description": "API для доступа к правилам художественной гимнастики 2025-2028",
        "version": "1.0.0",
        "endpoints": {
            "rules": "/api/rules",
            "schemas": "/api/schemas",
            "export": "/api/export",
            "docs": "/api/docs"
        },
        "sources": ["FIG", "ВФХГ"],
        "cycle": "2025-2028"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
