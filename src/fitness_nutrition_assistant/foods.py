import json
from pathlib import Path

from minsearch import Index

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def load_foods(path=DATA_DIR / "foods.json"):
    with open(path) as f:
        return json.load(f)


class FoodSearch:
    def __init__(self, foods=None):
        if foods is None:
            foods = load_foods()
        self.index = Index(
            text_fields=["name", "category"],
            keyword_fields=["category"],
        )
        self.index.fit(foods)

    def search_foods(self, query: str) -> list[dict]:
        """
        Search the food composition database (USDA Foundation Foods).

        query: food name in English (e.g. "egg", "chicken breast", "lentils").

        Nutrient values are per 100 g of food. A value of None means
        there is no data for that nutrient: never make it up.
        """
        return self.index.search(
            query,
            boost_dict={"name": 3.0, "category": 1.0},
            num_results=5,
        )