from fitness_nutrition_assistant.exercises import ExerciseSearch
from fitness_nutrition_assistant.foods import FoodSearch

ex_search = ExerciseSearch()
food_search = FoodSearch()

print("=== Ejercicios: biceps, mancuernas, principiante ===")
for r in ex_search.search_exercises("biceps", equipment="dumbbell", level="beginner"):
    print(f"- {r['name']} ({r['equipment']}, {r['level']})")

print()
print("=== Alimentos: chicken breast ===")
for r in food_search.search_foods("chicken breast"):
    print(f"- {r['name']}: {r['energy_kcal']} kcal, {r['protein_g']} g proteína")