# app/demo_cli.py
"""
FitCoachAI MVP demo (CLI):
User profile -> BMR/TDEE -> calorie & macros plan (rules engine)

Run:
python app/demo_cli.py
"""

import os
import sys

# Make project root importable when running as a script
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from core.bmr_tdee import UserProfile, bmr_mifflin_st_jeor, tdee
from core.rules_engine import build_calorie_plan


def main():
    # ✅ Change these values to test different cases
    profile = UserProfile(
        sex="female",
        age=29,
        height_cm=158,
        weight_kg=60,
        activity_level="moderate",  # sedentary | light | moderate | active | very_active
        goal="lose_fat"             # lose_fat | maintain | gain_muscle
    )

    bmr = bmr_mifflin_st_jeor(profile)
    tdee_value = tdee(profile)

    plan = build_calorie_plan(tdee_value, profile.weight_kg, profile.goal)

    print("\n=== FitCoachAI MVP Demo (v0.1) ===")
    print(f"Profile: sex={profile.sex}, age={profile.age}, height={profile.height_cm} cm, weight={profile.weight_kg} kg")
    print(f"Activity level: {profile.activity_level} | Goal: {profile.goal}")
    print("----------------------------------")
    print(f"BMR:  {round(bmr, 1)} kcal/day")
    print(f"TDEE: {round(tdee_value, 1)} kcal/day")
    print("----------------------------------")
    print(f"Target calories: {plan.target_kcal} kcal/day")
    print(f"Delta (deficit/surplus): {plan.deficit_or_surplus_kcal} kcal/day")
    print(f"Macros (g/day): Protein {plan.protein_g} | Fat {plan.fat_g} | Carbs {plan.carbs_g}")
    print("==================================\n")


if __name__ == "__main__":
    main()
