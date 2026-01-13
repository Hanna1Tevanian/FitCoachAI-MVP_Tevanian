"""Core energy calculations: BMR + TDEE.
Formula: Mifflin-St Jeor.
"""

from dataclasses import dataclass

ACTIVITY_MULTIPLIERS = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "active": 1.725,
    "very_active": 1.9,
}

@dataclass(frozen=True)
class UserProfile:
    sex: str              # 'female' or 'male'
    age: int
    height_cm: float
    weight_kg: float
    activity_level: str   # keys from ACTIVITY_MULTIPLIERS
    goal: str             # 'lose_fat' | 'maintain' | 'gain_muscle'

def bmr_mifflin_st_jeor(profile: UserProfile) -> float:
    """Return BMR (kcal/day)."""
    s = 5 if profile.sex == "male" else -161
    return 10 * profile.weight_kg + 6.25 * profile.height_cm - 5 * profile.age + s

def tdee(profile: UserProfile) -> float:
    """Return TDEE (kcal/day)."""
    mult = ACTIVITY_MULTIPLIERS.get(profile.activity_level)
    if mult is None:
        raise ValueError(f"Unknown activity_level: {profile.activity_level}")
    return bmr_mifflin_st_jeor(profile) * mult

if __name__ == "__main__":
    profile = UserProfile(
        sex="female",
        age=29,
        height_cm=158,
        weight_kg=60,
        activity_level="moderate",
        goal="lose_fat"
    )

    print("BMR:", round(bmr_mifflin_st_jeor(profile), 1), "kcal/day")
    print("TDEE:", round(tdee(profile), 1), "kcal/day")
