"""
Simplified Recommended Dietary Allowances (RDA) / Adequate Intakes (AI)
based on NIH / National Academies DRI data for common age/gender groups.
Values are approximate daily targets for educational purposes.
"""

# Key nutrients we track (units noted)
# calories are estimated using Harris-Benedict / Mifflin roughly; others are RDA/AI

RDA = {
    # Structure: age_group -> gender -> nutrient -> value
    # Age groups: "1-3", "4-8", "9-13", "14-18", "19-30", "31-50", "51+"
    "1-3": {
        "Male": {
            "Calories (kcal)": 1000,
            "Protein (g)": 13,
            "Carbohydrates (g)": 130,
            "Total Fat (g)": 35,  # approx 30-40% of kcal
            "Fiber (g)": 19,
            "Vitamin A (mcg)": 300,
            "Vitamin C (mg)": 15,
            "Vitamin D (mcg)": 15,
            "Calcium (mg)": 700,
            "Iron (mg)": 7,
            "Magnesium (mg)": 80,
            "Potassium (mg)": 3000,
            "Zinc (mg)": 3,
        },
        "Female": {
            "Calories (kcal)": 1000,
            "Protein (g)": 13,
            "Carbohydrates (g)": 130,
            "Total Fat (g)": 35,
            "Fiber (g)": 19,
            "Vitamin A (mcg)": 300,
            "Vitamin C (mg)": 15,
            "Vitamin D (mcg)": 15,
            "Calcium (mg)": 700,
            "Iron (mg)": 7,
            "Magnesium (mg)": 80,
            "Potassium (mg)": 3000,
            "Zinc (mg)": 3,
        },
    },
    "4-8": {
        "Male": {
            "Calories (kcal)": 1400,
            "Protein (g)": 19,
            "Carbohydrates (g)": 130,
            "Total Fat (g)": 50,
            "Fiber (g)": 25,
            "Vitamin A (mcg)": 400,
            "Vitamin C (mg)": 25,
            "Vitamin D (mcg)": 15,
            "Calcium (mg)": 1000,
            "Iron (mg)": 10,
            "Magnesium (mg)": 130,
            "Potassium (mg)": 3800,
            "Zinc (mg)": 5,
        },
        "Female": {
            "Calories (kcal)": 1200,
            "Protein (g)": 19,
            "Carbohydrates (g)": 130,
            "Total Fat (g)": 45,
            "Fiber (g)": 25,
            "Vitamin A (mcg)": 400,
            "Vitamin C (mg)": 25,
            "Vitamin D (mcg)": 15,
            "Calcium (mg)": 1000,
            "Iron (mg)": 10,
            "Magnesium (mg)": 130,
            "Potassium (mg)": 3800,
            "Zinc (mg)": 5,
        },
    },
    "9-13": {
        "Male": {
            "Calories (kcal)": 1800,
            "Protein (g)": 34,
            "Carbohydrates (g)": 130,
            "Total Fat (g)": 60,
            "Fiber (g)": 31,
            "Vitamin A (mcg)": 600,
            "Vitamin C (mg)": 45,
            "Vitamin D (mcg)": 15,
            "Calcium (mg)": 1300,
            "Iron (mg)": 8,
            "Magnesium (mg)": 240,
            "Potassium (mg)": 4500,
            "Zinc (mg)": 8,
        },
        "Female": {
            "Calories (kcal)": 1600,
            "Protein (g)": 34,
            "Carbohydrates (g)": 130,
            "Total Fat (g)": 55,
            "Fiber (g)": 26,
            "Vitamin A (mcg)": 600,
            "Vitamin C (mg)": 45,
            "Vitamin D (mcg)": 15,
            "Calcium (mg)": 1300,
            "Iron (mg)": 8,
            "Magnesium (mg)": 240,
            "Potassium (mg)": 4500,
            "Zinc (mg)": 8,
        },
    },
    "14-18": {
        "Male": {
            "Calories (kcal)": 2800,
            "Protein (g)": 52,
            "Carbohydrates (g)": 130,
            "Total Fat (g)": 90,
            "Fiber (g)": 38,
            "Vitamin A (mcg)": 900,
            "Vitamin C (mg)": 75,
            "Vitamin D (mcg)": 15,
            "Calcium (mg)": 1300,
            "Iron (mg)": 11,
            "Magnesium (mg)": 410,
            "Potassium (mg)": 4700,
            "Zinc (mg)": 11,
        },
        "Female": {
            "Calories (kcal)": 2000,
            "Protein (g)": 46,
            "Carbohydrates (g)": 130,
            "Total Fat (g)": 65,
            "Fiber (g)": 26,
            "Vitamin A (mcg)": 700,
            "Vitamin C (mg)": 65,
            "Vitamin D (mcg)": 15,
            "Calcium (mg)": 1300,
            "Iron (mg)": 15,
            "Magnesium (mg)": 360,
            "Potassium (mg)": 4700,
            "Zinc (mg)": 9,
        },
    },
    "19-30": {
        "Male": {
            "Calories (kcal)": 2600,
            "Protein (g)": 56,
            "Carbohydrates (g)": 130,
            "Total Fat (g)": 85,
            "Fiber (g)": 38,
            "Vitamin A (mcg)": 900,
            "Vitamin C (mg)": 90,
            "Vitamin D (mcg)": 15,
            "Calcium (mg)": 1000,
            "Iron (mg)": 8,
            "Magnesium (mg)": 400,
            "Potassium (mg)": 3400,
            "Zinc (mg)": 11,
        },
        "Female": {
            "Calories (kcal)": 2000,
            "Protein (g)": 46,
            "Carbohydrates (g)": 130,
            "Total Fat (g)": 65,
            "Fiber (g)": 25,
            "Vitamin A (mcg)": 700,
            "Vitamin C (mg)": 75,
            "Vitamin D (mcg)": 15,
            "Calcium (mg)": 1000,
            "Iron (mg)": 18,
            "Magnesium (mg)": 310,
            "Potassium (mg)": 2600,
            "Zinc (mg)": 8,
        },
    },
    "31-50": {
        "Male": {
            "Calories (kcal)": 2400,
            "Protein (g)": 56,
            "Carbohydrates (g)": 130,
            "Total Fat (g)": 80,
            "Fiber (g)": 38,
            "Vitamin A (mcg)": 900,
            "Vitamin C (mg)": 90,
            "Vitamin D (mcg)": 15,
            "Calcium (mg)": 1000,
            "Iron (mg)": 8,
            "Magnesium (mg)": 420,
            "Potassium (mg)": 3400,
            "Zinc (mg)": 11,
        },
        "Female": {
            "Calories (kcal)": 1800,
            "Protein (g)": 46,
            "Carbohydrates (g)": 130,
            "Total Fat (g)": 60,
            "Fiber (g)": 25,
            "Vitamin A (mcg)": 700,
            "Vitamin C (mg)": 75,
            "Vitamin D (mcg)": 15,
            "Calcium (mg)": 1000,
            "Iron (mg)": 18,
            "Magnesium (mg)": 320,
            "Potassium (mg)": 2600,
            "Zinc (mg)": 8,
        },
    },
    "51+": {
        "Male": {
            "Calories (kcal)": 2200,
            "Protein (g)": 56,
            "Carbohydrates (g)": 130,
            "Total Fat (g)": 70,
            "Fiber (g)": 30,
            "Vitamin A (mcg)": 900,
            "Vitamin C (mg)": 90,
            "Vitamin D (mcg)": 20,
            "Calcium (mg)": 1200,
            "Iron (mg)": 8,
            "Magnesium (mg)": 420,
            "Potassium (mg)": 3400,
            "Zinc (mg)": 11,
        },
        "Female": {
            "Calories (kcal)": 1600,
            "Protein (g)": 46,
            "Carbohydrates (g)": 130,
            "Total Fat (g)": 55,
            "Fiber (g)": 21,
            "Vitamin A (mcg)": 700,
            "Vitamin C (mg)": 75,
            "Vitamin D (mcg)": 20,
            "Calcium (mg)": 1200,
            "Iron (mg)": 8,
            "Magnesium (mg)": 320,
            "Potassium (mg)": 2600,
            "Zinc (mg)": 8,
        },
    },
}

# Mapping of USDA nutrient names / IDs to our keys (common ones)
# USDA nutrient IDs (from FoodData Central)
NUTRIENT_MAP = {
    "Energy": "Calories (kcal)",
    "Protein": "Protein (g)",
    "Carbohydrate, by difference": "Carbohydrates (g)",
    "Total lipid (fat)": "Total Fat (g)",
    "Fiber, total dietary": "Fiber (g)",
    "Vitamin A, RAE": "Vitamin A (mcg)",
    "Vitamin C, total ascorbic acid": "Vitamin C (mg)",
    "Vitamin D (D2 + D3)": "Vitamin D (mcg)",
    "Calcium, Ca": "Calcium (mg)",
    "Iron, Fe": "Iron (mg)",
    "Magnesium, Mg": "Magnesium (mg)",
    "Potassium, K": "Potassium (mg)",
    "Zinc, Zn": "Zinc (mg)",
}

# Friendly food suggestions for deficiencies
FOOD_SUGGESTIONS = {
    "Protein (g)": ["Eggs", "Chicken breast", "Greek yogurt", "Lentils", "Tofu", "Fish"],
    "Carbohydrates (g)": ["Brown rice", "Oats", "Sweet potato", "Banana", "Whole wheat bread"],
    "Total Fat (g)": ["Avocado", "Nuts", "Olive oil", "Salmon", "Seeds"],
    "Fiber (g)": ["Oats", "Beans", "Broccoli", "Apple (with skin)", "Chia seeds", "Lentils"],
    "Vitamin A (mcg)": ["Carrots", "Sweet potato", "Spinach", "Kale", "Mango"],
    "Vitamin C (mg)": ["Oranges", "Strawberries", "Bell peppers", "Kiwi", "Broccoli"],
    "Vitamin D (mcg)": ["Fatty fish (salmon)", "Fortified milk", "Egg yolks", "Mushrooms (UV exposed)"],
    "Calcium (mg)": ["Milk", "Yogurt", "Cheese", "Tofu (calcium-set)", "Leafy greens", "Almonds"],
    "Iron (mg)": ["Spinach", "Red meat", "Lentils", "Fortified cereals", "Pumpkin seeds"],
    "Magnesium (mg)": ["Nuts", "Seeds", "Whole grains", "Spinach", "Dark chocolate"],
    "Potassium (mg)": ["Banana", "Potato", "Spinach", "Avocado", "Beans"],
    "Zinc (mg)": ["Oysters", "Beef", "Pumpkin seeds", "Chickpeas", "Cashews"],
    "Calories (kcal)": ["Nuts", "Avocado", "Whole grains", "Lean meats", "Healthy oils"],
}


def get_age_group(age: int) -> str:
    if age <= 3:
        return "1-3"
    if age <= 8:
        return "4-8"
    if age <= 13:
        return "9-13"
    if age <= 18:
        return "14-18"
    if age <= 30:
        return "19-30"
    if age <= 50:
        return "31-50"
    return "51+"


def get_rda(age: int, gender: str) -> dict:
    group = get_age_group(age)
    gender = gender.capitalize()
    if gender not in ("Male", "Female"):
        gender = "Male"
    return RDA.get(group, RDA["19-30"]).get(gender, RDA["19-30"]["Male"]).copy()
