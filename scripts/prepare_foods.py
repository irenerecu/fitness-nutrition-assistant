import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
USDA_DIR = DATA_DIR / "usda"

NUTRIENTS = {
    "energy_kcal": ["Energy", "Energy (Atwater General Factors)", "Energy (Atwater Specific Factors)"],
    "protein_g": ["Protein"],
    "fat_g": ["Total lipid (fat)"],
    "saturated_fat_g": ["Fatty acids, total saturated"],
    "carbs_g": ["Carbohydrate, by difference", "Carbohydrate, by summation"],
    "fiber_g": ["Fiber, total dietary", "Total dietary fiber (AOAC 2011.25)"],
    "sugars_g": ["Sugars, Total", "Total Sugars"],
    "sodium_mg": ["Sodium, Na"],
}


def get_nutrient(food, candidates):
    values = {}
    for n in food["foodNutrients"]:
        name = n["nutrient"]["name"]
        unit = n["nutrient"]["unitName"]
        if name == "Energy" and unit != "kcal":
            continue
        values[name] = n.get("amount")
    for name in candidates:
        value = values.get(name)
        if value is not None:
            return max(value, 0)
    return None


def prepare_food(food):
    doc = {
        "id": food["fdcId"],
        "name": food["description"],
        "category": food["foodCategory"]["description"],
    }
    for key, candidates in NUTRIENTS.items():
        doc[key] = get_nutrient(food, candidates)
    return doc


json_path = list(USDA_DIR.glob("*.json"))[0]
with open(json_path) as f:
    foods = json.load(f)["FoundationFoods"]

food_docs = [prepare_food(f) for f in foods]

with open(DATA_DIR / "foods.json", "w") as f:
    json.dump(food_docs, f, indent=2)

print(f"Guardados {len(food_docs)} alimentos en {DATA_DIR / 'foods.json'}")