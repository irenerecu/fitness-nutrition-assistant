import json
from pathlib import Path

from minsearch import Index

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def load_exercises(path=DATA_DIR / "exercises.json"):
    with open(path) as f:
        return json.load(f)


def prepare_exercise(e):
    return {
        "id": e["id"],
        "name": e["name"],
        "primary_muscles": ", ".join(e["primaryMuscles"]),
        "secondary_muscles": ", ".join(e["secondaryMuscles"]),
        "instructions": " ".join(e["instructions"]),
        "category": e["category"],
        "level": e["level"],
        "equipment": e["equipment"] or "unknown",
        "force": e["force"] or "unknown",
        "mechanic": e["mechanic"] or "unknown",
    }


class ExerciseSearch:
    def __init__(self, exercises=None):
        if exercises is None:
            exercises = load_exercises()
        docs = [prepare_exercise(e) for e in exercises]
        self.index = Index(
            text_fields=["name", "primary_muscles", "secondary_muscles", "instructions"],
            keyword_fields=["category", "level", "equipment", "force", "mechanic"],
        )
        self.index.fit(docs)

    def search_exercises(
        self,
        query: str,
        equipment: str | None = None,
        level: str | None = None,
        category: str | None = None,
        num_results: int = 5,
    ) -> list[dict]:
        """
        Search the exercise database.

        query: muscles, exercise names or movements, in English (e.g. "biceps", "squat").
        equipment: filter by equipment, e.g. "dumbbell", "barbell", "body only".
        level: filter by level: "beginner", "intermediate" or "expert".
        category: filter by type, e.g. "strength", "stretching", "cardio".
        """
        filters = {}
        if equipment:
            filters["equipment"] = equipment
        if level:
            filters["level"] = level
        if category:
            filters["category"] = category

        boost = {
            "name": 3.0,
            "primary_muscles": 2.0,
            "secondary_muscles": 0.5,
            "instructions": 0.5,
        }
        return self.index.search(
            query,
            filter_dict=filters,
            boost_dict=boost,
            num_results=num_results,
        )