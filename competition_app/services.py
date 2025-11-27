"""Сервисы для управления соревнованиями."""

from typing import List, Optional, Dict, Any
from datetime import datetime
from .models import Competition, Athlete, Routine, Score, Result


class CompetitionService:
    """Сервис управления соревнованиями."""

    def __init__(self):
        """Инициализация сервиса."""
        # В реальной системе это была бы база данных
        self.competitions: Dict[str, Competition] = {}
        self.athletes: Dict[str, Athlete] = {}
        self.routines: Dict[str, Routine] = {}

    def create_competition(self, competition: Competition) -> Competition:
        """Создание соревнования."""
        self.competitions[competition.id] = competition
        return competition

    def get_competition(self, competition_id: str) -> Optional[Competition]:
        """Получение соревнования по ID."""
        return self.competitions.get(competition_id)

    def get_all_competitions(self) -> List[Competition]:
        """Получение всех соревнований."""
        return list(self.competitions.values())

    def register_athlete(self, athlete: Athlete) -> Athlete:
        """Регистрация спортсменки."""
        self.athletes[athlete.id] = athlete
        return athlete

    def get_athletes(self, competition_id: str) -> List[Athlete]:
        """Получение спортсменок соревнования."""
        return [a for a in self.athletes.values() if a.competition_id == competition_id]

    def create_routine(self, routine: Routine) -> Routine:
        """Создание выступления."""
        self.routines[routine.id] = routine
        return routine

    def get_routine(self, routine_id: str) -> Optional[Routine]:
        """Получение выступления."""
        return self.routines.get(routine_id)

    def get_routines(self, competition_id: str) -> List[Routine]:
        """Получение выступлений соревнования."""
        return [r for r in self.routines.values() if r.competition_id == competition_id]

    def update_routine_score(self, routine_id: str, final_score: float):
        """Обновление оценки выступления."""
        routine = self.routines.get(routine_id)
        if routine:
            routine.final_score = final_score
            routine.status = "completed"

    def get_results(self, competition_id: str) -> List[Result]:
        """Получение результатов соревнования."""
        routines = self.get_routines(competition_id)
        athletes = {a.id: a for a in self.get_athletes(competition_id)}

        results = []
        for routine in routines:
            if routine.final_score is not None:
                athlete = athletes.get(routine.athlete_id)
                if athlete:
                    result = Result(
                        athlete_id=athlete.id,
                        athlete_name=athlete.name,
                        team=athlete.team,
                        apparatus=routine.apparatus,
                        d_score=0.0,  # Будет рассчитано ScoringService
                        e_score=0.0,
                        final_score=routine.final_score,
                        rank=routine.rank or 0
                    )
                    results.append(result)

        # Сортировка по оценке
        results.sort(key=lambda x: x.final_score, reverse=True)

        # Присвоение мест
        for i, result in enumerate(results, 1):
            result.rank = i

        return results

    def get_live_data(self, competition_id: str) -> Dict[str, Any]:
        """Получение live данных соревнования."""
        competition = self.get_competition(competition_id)
        routines = self.get_routines(competition_id)

        current_routine = next((r for r in routines if r.status == "in_progress"), None)
        upcoming_routines = [r for r in routines if r.status == "scheduled"][:5]

        return {
            "competition": competition.model_dump() if competition else None,
            "current_routine": current_routine.model_dump() if current_routine else None,
            "upcoming": [r.model_dump() for r in upcoming_routines],
            "results": [r.model_dump() for r in self.get_results(competition_id)[:10]]
        }


class ScoringService:
    """Сервис оценивания."""

    def __init__(self):
        """Инициализация сервиса."""
        self.scores: Dict[str, List[Score]] = {}  # routine_id -> scores

    def get_difficulty_values(self) -> Dict[str, float]:
        """Получение стоимости элементов сложности."""
        return {
            'A': 0.10, 'B': 0.20, 'C': 0.30, 'D': 0.40,
            'E': 0.50, 'F': 0.60, 'G': 0.70, 'H': 0.80, 'I': 0.90
        }

    def submit_score(self, score: Score):
        """Отправка оценки."""
        if score.routine_id not in self.scores:
            self.scores[score.routine_id] = []
        self.scores[score.routine_id].append(score)

    def all_scores_received(self, routine_id: str) -> bool:
        """Проверка, все ли оценки получены."""
        scores = self.scores.get(routine_id, [])

        # Проверяем наличие D и E оценок
        has_d = any(s.panel_type == "D" for s in scores)
        has_e = any(s.panel_type == "E" for s in scores)

        return has_d and has_e

    def calculate_final_score(self, routine_id: str) -> float:
        """Расчет итоговой оценки."""
        scores = self.scores.get(routine_id, [])

        d_scores = [s.score for s in scores if s.panel_type == "D"]
        e_scores = [s.score for s in scores if s.panel_type == "E"]
        a_scores = [s.score for s in scores if s.panel_type == "A"]

        # D-оценка: среднее или единственная
        d_score = sum(d_scores) / len(d_scores) if d_scores else 0.0

        # E-оценка: среднее после отбрасывания крайних
        if len(e_scores) > 2:
            e_scores_sorted = sorted(e_scores)
            e_score = sum(e_scores_sorted[1:-1]) / len(e_scores_sorted[1:-1])
        else:
            e_score = sum(e_scores) / len(e_scores) if e_scores else 0.0

        # A-оценка (опционально)
        a_score = sum(a_scores) / len(a_scores) if a_scores else 0.0

        # Итоговая оценка
        final_score = d_score + e_score + a_score

        return round(final_score, 3)
