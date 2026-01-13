"""
Rules engine: safe calorie targets & macro suggestions (MVP v0.1)

Goal:
- take TDEE
- apply safe deficit/surplus
- return daily target calories + suggested macros
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class CaloriePlan:
    tdee: float
    target_kcal: int
    deficit_or_surplus_kcal: int
    protein_g: int
    fat_g: int
    carbs_g: int


def clamp(value: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, value))


def compute_target_calories(tdee: float, goal: str) -> tuple[int, int]:
    """
    Returns: (target_kcal, delta_kcal)
    delta_kcal is negative for deficit, positive for surplus.
    """
    goal = goal.strip().lower()

    if goal == "lose_fat":
        # safe deficit range: 10–25%
        target = tdee * 0.80
        delta = target - tdee
    elif goal == "maintain":
        target = tdee
        delta = 0
    elif goal == "gain_muscle":
        # conservative surplus: 5–15%
        target = tdee * 1.10
        delta = target - tdee
    else:
        raise ValueError("Unknown goal. Use: 'lose_fat', 'maintain', 'gain_muscle'")

    return int(round(target)), int(round(delta))


def macros_from_target(target_kcal: int, weight_kg: float, goal: str) -> tuple[int, int, int]:
    """
    Simple, explainable macro heuristic for MVP.

    Protein:
      - lose_fat: 1.8 g/kg
      - maintain: 1.6 g/kg
      - gain_muscle: 2.0 g/kg

    Fat:
      - 0.8 g/kg (clamped to 40–90 g)

    Carbs:
      - remaining calories
    """
    goal = goal.strip().lower()

    if goal == "lose_fat":
        protein = 1.8 * weight_kg
    elif goal == "maintain":
        protein = 1.6 * weight_kg
    elif goal == "gain_muscle":
        protein = 2.0 * weight_kg
    else:
        raise ValueError("Unknown goal. Use: 'lose_fat', 'maintain', 'gain_muscle'")

    fat = 0.8 * weight_kg

    protein_g = int(round(protein))
    fat_g = int(round(clamp(fat, 40, 90)))

    # kcal from protein/fat
    kcal_pf = protein_g * 4 + fat_g * 9
    remaining = max(target_kcal - kcal_pf, 0)
    carbs_g = int(round(remaining / 4))

    return protein_g, fat_g, carbs_g


def build_calorie_plan(tdee: float, weight_kg: float, goal: str) -> CaloriePlan:
    target_kcal, delta = compute_target_calories(tdee, goal)
    p, f, c = macros_from_target(target_kcal, weight_kg, goal)

    return CaloriePlan(
        tdee=round(tdee, 1),
        target_kcal=target_kcal,
        deficit_or_surplus_kcal=delta,
        protein_g=p,
        fat_g=f,
        carbs_g=c,
    )


if __name__ == "__main__":
    # Example run (you can change numbers)
    tdee_value = 1986.3
    weight = 60
    goal = "lose_fat"

    plan = build_calorie_plan(tdee_value, weight, goal)

    print("TDEE:", plan.tdee, "kcal/day")
    print("Goal:", goal)
    print("Target calories:", plan.target_kcal, "kcal/day")
    print("Delta (deficit/surplus):", plan.deficit_or_surplus_kcal, "kcal/day")
    print("Macros (g/day): Protein", plan.protein_g, "| Fat", plan.fat_g, "| Carbs", plan.carbs_g)
