"""
Пример 2: Работа со схемами данных.

Этот пример демонстрирует создание и валидацию структурированных данных
с использованием Pydantic схем.
"""

from datetime import datetime
from gymnastics_rules.schemas.base import RuleSource, AgeCategory, ProgramType, DocumentType
from gymnastics_rules.schemas.scoring import DifficultyElement, DifficultyScore, ExecutionScore, ScoringSystem
from gymnastics_rules.schemas.competition import CompetitionRules, CompetitionFormat, RoutineRequirements
import json


def example_difficulty_elements():
    """Пример создания элементов сложности."""
    print("\n" + "=" * 80)
    print("Пример создания элементов сложности")
    print("=" * 80)

    # Создание элементов
    elements = [
        DifficultyElement(
            id="elem-001",
            name="Forward Split Jump",
            code="A.101",
            value=0.30,
            description="Jump with forward split position",
            apparatus=None,
            body_group="Jumps/Leaps",
            requirements=["180° split", "Vertical take-off"],
            penalties=["Insufficient split: -0.10", "Bent legs: -0.10"]
        ),
        DifficultyElement(
            id="elem-002",
            name="Attitude Balance",
            code="B.201",
            value=0.40,
            description="Balance in attitude position",
            apparatus=None,
            body_group="Balances",
            requirements=["Hold 1 second", "180° leg position"],
            penalties=["Loss of balance: -0.30", "Insufficient hold: -0.10"]
        ),
        DifficultyElement(
            id="elem-003",
            name="High Throw with Rotation",
            code="C.301",
            value=0.50,
            description="High apparatus throw during rotation",
            apparatus="Ball",
            body_group="Rotations",
            requirements=["Height minimum 3m", "Complete rotation"],
            penalties=["Low throw: -0.20", "Drop: -0.50"]
        )
    ]

    print("\nСозданные элементы:")
    for elem in elements:
        print(f"\n  {elem.name} ({elem.code})")
        print(f"    Стоимость: {elem.value}")
        print(f"    Группа: {elem.body_group}")
        if elem.apparatus:
            print(f"    Предмет: {elem.apparatus}")
        print(f"    Требования: {', '.join(elem.requirements)}")

    return elements


def example_scoring_system():
    """Пример создания системы оценивания."""
    print("\n" + "=" * 80)
    print("Пример создания системы оценивания")
    print("=" * 80)

    # D-оценка
    d_score = DifficultyScore(
        max_elements=9,
        body_difficulty={
            "A": 0.10, "B": 0.20, "C": 0.30, "D": 0.40,
            "E": 0.50, "F": 0.60, "G": 0.70, "H": 0.80, "I": 0.90
        },
        apparatus_difficulty={
            "throws": 0.40,
            "handling": 0.30,
            "under_throws": 0.50
        },
        dance_steps={
            "step_combination": 0.20
        }
    )

    # E-оценка
    e_score = ExecutionScore(
        starting_score=10.0,
        technical_deductions={
            "small_fault": 0.10,
            "medium_fault": 0.30,
            "large_fault": 0.50
        },
        artistic_deductions={
            "small_fault": 0.10,
            "medium_fault": 0.30
        },
        deduction_ranges={
            "small": (0.05, 0.15),
            "medium": (0.20, 0.40),
            "large": (0.50, 1.00)
        }
    )

    # Полная система оценивания
    scoring_system = ScoringSystem(
        id="scoring-senior-individual",
        title="Senior Individual Scoring System",
        description="Scoring system for senior individual routines",
        source=RuleSource.FIG,
        document_type=DocumentType.CODE_OF_POINTS,
        version="2025-2028",
        valid_from=datetime(2025, 1, 1),
        age_category=AgeCategory.SENIOR,
        program_type=ProgramType.INDIVIDUAL,
        difficulty_score=d_score,
        execution_score=e_score,
        final_score_calculation="D + E - Neutral Deductions"
    )

    print(f"\nСистема оценивания: {scoring_system.title}")
    print(f"Категория: {scoring_system.age_category}")
    print(f"Тип программы: {scoring_system.program_type}")
    print(f"\nD-оценка:")
    print(f"  Максимум элементов: {scoring_system.difficulty_score.max_elements}")
    print(f"  Стоимость элементов: {scoring_system.difficulty_score.body_difficulty}")
    print(f"\nE-оценка:")
    print(f"  Начальная оценка: {scoring_system.execution_score.starting_score}")
    print(f"  Технические сбавки: {scoring_system.execution_score.technical_deductions}")
    print(f"\nФормула итоговой оценки: {scoring_system.final_score_calculation}")

    return scoring_system


def example_competition_rules():
    """Пример создания правил соревнований."""
    print("\n" + "=" * 80)
    print("Пример создания правил соревнований")
    print("=" * 80)

    # Формат соревнований
    competition_format = CompetitionFormat(
        name="World Cup Format",
        rounds=["Qualification", "Finals"],
        qualification_criteria={
            "top_n": 8,
            "from_qualification": True
        },
        number_of_participants={
            "qualification": 24,
            "finals": 8
        }
    )

    # Требования к упражнению
    routine_requirements = RoutineRequirements(
        duration_min=75.0,
        duration_max=90.0,
        apparatus_count=1,
        required_elements=[
            "5 body difficulty elements",
            "2 apparatus mastery elements",
            "1 dance step combination"
        ],
        forbidden_elements=[
            "Acrobatic elements",
            "Static poses over 2 seconds"
        ],
        music_requirements={
            "type": "instrumental or with vocals",
            "style": "free choice",
            "volume": "appropriate for venue"
        }
    )

    print(f"\nФормат соревнований: {competition_format.name}")
    print(f"Раунды: {', '.join(competition_format.rounds)}")
    print(f"Участники в финале: {competition_format.number_of_participants['finals']}")

    print(f"\nТребования к упражнению:")
    print(f"  Длительность: {routine_requirements.duration_min}-{routine_requirements.duration_max} сек")
    print(f"  Количество предметов: {routine_requirements.apparatus_count}")
    print(f"  Обязательные элементы:")
    for elem in routine_requirements.required_elements:
        print(f"    - {elem}")


def export_to_json():
    """Экспорт примеров в JSON."""
    print("\n" + "=" * 80)
    print("Экспорт данных в JSON")
    print("=" * 80)

    elements = example_difficulty_elements()
    scoring = example_scoring_system()

    # Экспорт элементов
    elements_json = [elem.model_dump() for elem in elements]
    with open("examples/difficulty_elements.json", "w", encoding="utf-8") as f:
        json.dump(elements_json, f, ensure_ascii=False, indent=2, default=str)
    print(f"\nЭлементы экспортированы в: examples/difficulty_elements.json")

    # Экспорт системы оценивания
    scoring_json = scoring.model_dump()
    with open("examples/scoring_system.json", "w", encoding="utf-8") as f:
        json.dump(scoring_json, f, ensure_ascii=False, indent=2, default=str)
    print(f"Система оценивания экспортирована в: examples/scoring_system.json")


def main():
    """Основная функция примера."""
    print("=" * 80)
    print("ПРИМЕР 2: Работа со схемами данных")
    print("=" * 80)

    elements = example_difficulty_elements()
    scoring = example_scoring_system()
    example_competition_rules()
    export_to_json()

    print("\n" + "=" * 80)
    print("ЗАВЕРШЕНО!")
    print("=" * 80)


if __name__ == "__main__":
    main()
