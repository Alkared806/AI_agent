EXERCISE_DB = {
    "pushups": {
        "muscles": ["chest", "triceps"],
        "duration": 60,
        "requires_equipment": False,
        "contraindications": ["wrist", "shoulder"]
    },
    "squats": {
        "muscles": ["legs", "glutes"],
        "duration": 45,
        "requires_equipment": False,
        "contraindications": ["knee"]
    }
}

def generate_workout(duration: int, muscles: list, equipment: bool = False, injuries: list = None):
    # Фильтрация упражнений по параметрам
    suitable_exercises = []
    for name, ex in EXERCISE_DB.items():
        if any(m in ex["muscles"] for m in muscles):
            if not ex["requires_equipment"] or equipment:
                if not injuries or not any(i in ex["contraindications"] for i in injuries):
                    suitable_exercises.append((name, ex))
    
    # Подбор комбинации упражнений под duration
    # ... (реализация логики подбора)
    return selected_exercises