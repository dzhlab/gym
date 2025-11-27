"""
Прототип веб-приложения для управления соревнованиями по художественной гимнастике.

Основано на техническом задании, сгенерированном модулем сбора правил.
"""

from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
from datetime import datetime
import uuid

from .models import Competition, Athlete, Routine, Score
from .services import CompetitionService, ScoringService

app = FastAPI(
    title="Gymnastics Competition Management",
    description="Прототип системы управления соревнованиями по художественной гимнастике",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files and templates
app.mount("/static", StaticFiles(directory="competition_app/static"), name="static")
templates = Jinja2Templates(directory="competition_app/templates")

# Services
competition_service = CompetitionService()
scoring_service = ScoringService()


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Главная страница."""
    competitions = competition_service.get_all_competitions()
    return templates.TemplateResponse("index.html", {
        "request": request,
        "competitions": competitions
    })


@app.get("/competition/new", response_class=HTMLResponse)
async def new_competition_form(request: Request):
    """Форма создания соревнования."""
    return templates.TemplateResponse("competition_form.html", {
        "request": request,
        "competition": None
    })


@app.post("/competition/create")
async def create_competition(
    name: str = Form(...),
    level: str = Form(...),
    start_date: str = Form(...),
    location: str = Form(...)
):
    """Создание нового соревнования."""
    competition = Competition(
        id=str(uuid.uuid4()),
        name=name,
        level=level,
        start_date=datetime.fromisoformat(start_date),
        location=location,
        status="scheduled"
    )

    competition_service.create_competition(competition)
    return RedirectResponse(url=f"/competition/{competition.id}", status_code=303)


@app.get("/competition/{competition_id}", response_class=HTMLResponse)
async def competition_detail(request: Request, competition_id: str):
    """Детали соревнования."""
    competition = competition_service.get_competition(competition_id)
    if not competition:
        raise HTTPException(status_code=404, detail="Соревнование не найдено")

    athletes = competition_service.get_athletes(competition_id)
    routines = competition_service.get_routines(competition_id)

    return templates.TemplateResponse("competition_detail.html", {
        "request": request,
        "competition": competition,
        "athletes": athletes,
        "routines": routines
    })


@app.post("/competition/{competition_id}/athlete/register")
async def register_athlete(
    competition_id: str,
    name: str = Form(...),
    birth_date: str = Form(...),
    category: str = Form(...),
    team: str = Form(...)
):
    """Регистрация спортсменки."""
    athlete = Athlete(
        id=str(uuid.uuid4()),
        name=name,
        birth_date=datetime.fromisoformat(birth_date),
        age_category=category,
        team=team,
        competition_id=competition_id
    )

    competition_service.register_athlete(athlete)
    return RedirectResponse(url=f"/competition/{competition_id}", status_code=303)


@app.get("/routine/judge/{routine_id}", response_class=HTMLResponse)
async def judging_interface(request: Request, routine_id: str):
    """Интерфейс судейства."""
    routine = competition_service.get_routine(routine_id)
    if not routine:
        raise HTTPException(status_code=404, detail="Выступление не найдено")

    return templates.TemplateResponse("judging.html", {
        "request": request,
        "routine": routine,
        "difficulty_values": scoring_service.get_difficulty_values()
    })


@app.post("/routine/{routine_id}/score")
async def submit_score(
    routine_id: str,
    judge_id: str = Form(...),
    panel_type: str = Form(...),  # D, E, or A
    score_value: float = Form(...),
    elements: Optional[str] = Form(None)
):
    """Отправка оценки."""
    score = Score(
        id=str(uuid.uuid4()),
        routine_id=routine_id,
        judge_id=judge_id,
        panel_type=panel_type,
        score=score_value,
        elements=elements.split(',') if elements else [],
        timestamp=datetime.now()
    )

    scoring_service.submit_score(score)

    # Расчет итоговой оценки если все оценки получены
    if scoring_service.all_scores_received(routine_id):
        final_score = scoring_service.calculate_final_score(routine_id)
        competition_service.update_routine_score(routine_id, final_score)

    return {"success": True, "score_id": score.id}


@app.get("/competition/{competition_id}/results", response_class=HTMLResponse)
async def competition_results(request: Request, competition_id: str):
    """Результаты соревнования."""
    competition = competition_service.get_competition(competition_id)
    if not competition:
        raise HTTPException(status_code=404, detail="Соревнование не найдено")

    results = competition_service.get_results(competition_id)

    return templates.TemplateResponse("results.html", {
        "request": request,
        "competition": competition,
        "results": results
    })


@app.get("/api/competition/{competition_id}/live")
async def live_scores(competition_id: str):
    """Live обновления результатов."""
    return competition_service.get_live_data(competition_id)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
