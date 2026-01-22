# knowledge_base.py

# Expert System Database: Maps ImageNet Class Names to Nutrient Levels & Health Status
# Expanded to cover more food groups (Tubers, Breads, Proteins)

FOOD_DATABASE = {
    # Healthy / Veggies / Fruits
    "head_cabbage": {
        "veg": "High", "carb": "Low", "protein": "Low", "is_healthy": True,
        "description": "Excellent source of fiber and vitamins."
    },
    "broccoli": {
        "veg": "High", "carb": "Low", "protein": "Medium", "is_healthy": True,
        "description": "Superfood! High in fiber and cancer-fighting compounds."
    },
    "cauliflower": {
        "veg": "High", "carb": "Low", "protein": "Low", "is_healthy": True,
        "description": "Great low-carb vegetable."
    },
    "cucumber": {
        "veg": "High", "carb": "Low", "protein": "None", "is_healthy": True,
        "description": "Hydrating and low calorie."
    },
    "zucchini": {
        "veg": "High", "carb": "Low", "protein": "Low", "is_healthy": True,
        "description": "Low calorie, nutrient dense."
    },
    "corn": {
        "veg": "Medium", "carb": "Medium", "protein": "Low", "is_healthy": True,
        "description": "Starchy vegetable, good source of energy."
    },
    "orange": {
        "veg": "Medium", "carb": "Medium", "protein": "Low", "is_healthy": True,
        "description": "High Vitamin C fruit."
    },
    "banana": {
        "veg": "Low", "carb": "High", "protein": "Low", "is_healthy": True,
        "description": "High potassium, good natural energy."
    },
    "strawberry": {
        "veg": "Medium", "carb": "Low", "protein": "None", "is_healthy": True,
        "description": "Low sugar fruit, high antioxidants."
    },
    "Granny_Smith": {
        "veg": "Medium", "carb": "Medium", "protein": "None", "is_healthy": True,
        "description": "Apple: Good fiber and healthy carbs."
    },
    "pomegranate": {
        "veg": "Medium", "carb": "High", "protein": "None", "is_healthy": True,
        "description": "Antioxidant rich fruit."
    },
    "fig": {
        "veg": "Medium", "carb": "High", "protein": "None", "is_healthy": True,
        "description": "Fiber rich fruit."
    },

    # Tubers / Starches (Carbs)
    "mashed_potato": {
        "veg": "Medium", "carb": "High", "protein": "Low", "is_healthy": False,
        "description": "Starchy tuber. Often high glycemic index if mashed."
    },
    "spaghetti_squash": {
        "veg": "High", "carb": "Medium", "protein": "Low", "is_healthy": True,
        "description": "Healthy alternative to pasta."
    },
    "acorn_squash": {
        "veg": "High", "carb": "Medium", "protein": "Low", "is_healthy": True,
        "description": "Nutrient dense starchy vegetable."
    },
    "butternut_squash": {
        "veg": "High", "carb": "Medium", "protein": "Low", "is_healthy": True,
        "description": "Rich in Vitamin A and fiber."
    },

    # Breads / Grains (Carbs)
    "French_loaf": {
        "veg": "None", "carb": "Very High", "protein": "Low", "is_healthy": False,
        "description": "Refined white flour. High carb."
    },
    "bagel": {
        "veg": "None", "carb": "Very High", "protein": "Low", "is_healthy": False,
        "description": "Dense calories and carbohydrates."
    },
    "pretzel": {
        "veg": "None", "carb": "Very High", "protein": "Low", "is_healthy": False,
        "description": "Simple carbs and salt."
    },
    "dough": {
        "veg": "None", "carb": "Very High", "protein": "Low", "is_healthy": False,
        "description": "Uncooked carb base."
    },

    # Junk / Heavy Carbs
    "cheeseburger": {
        "veg": "Low", "carb": "High", "protein": "High", "is_healthy": False,
        "description": "High saturated fat, sodium, and processed carbs."
    },
    "hotdog": {
        "veg": "None", "carb": "High", "protein": "Medium", "is_healthy": False,
        "description": "Processed meat, often high sodium and nitrates."
    },
    "pizza": {
        "veg": "Low", "carb": "Very High", "protein": "Medium", "is_healthy": False,
        "description": "Calorie dense, high sodium and grease."
    },
    "french_fries": {
        "veg": "Low", "carb": "High", "protein": "Low", "is_healthy": False,
        "description": "Fried starch, high unhealthy fats."
    },
    "carbonara": {
        "veg": "Low", "carb": "High", "protein": "Medium", "is_healthy": False,
        "description": "Very rich in fat and carbs. (Pasta/Rice based dishes)."
    },
    "spaghetti": { # Sometimes generic
        "veg": "Low", "carb": "Very High", "protein": "Low", "is_healthy": False,
        "description": "Pasta dish, high carbohydrates."
    },
    "burrito": {
        "veg": "Medium", "carb": "High", "protein": "High", "is_healthy": False,
        "description": "Calorie heavy with rice and tortillas."
    },
    "potpie": {
        "veg": "Medium", "carb": "High", "protein": "Medium", "is_healthy": False,
        "description": "Pastry crust adds high fat/carbs."
    },

    # Desserts
    "ice_cream": {
        "veg": "None", "carb": "Very High", "protein": "Low", "is_healthy": False,
        "description": "High sugar and saturated fat."
    },
    "chocolate_sauce": {
        "veg": "None", "carb": "Very High", "protein": "None", "is_healthy": False,
        "description": "Pure sugar and fat."
    },
    "trifle": {
         "veg": "None", "carb": "Very High", "protein": "Low", "is_healthy": False,
        "description": "Layered dessert, high sugar."
    },
    
    # Proteins (ImageNet is weak here for cooked meats, but detecting some)
    "meat_loaf": {
        "veg": "Low", "carb": "Medium", "protein": "High", "is_healthy": True,
        "description": "Good source of protein."
    },
    "consomme": {
         "veg": "Low", "carb": "Low", "protein": "Medium", "is_healthy": True,
        "description": "Clear broth, often meat-based."
    },
    "hot_pot": {
         "veg": "Medium", "carb": "Medium", "protein": "High", "is_healthy": True,
        "description": "Stew-like dish, usually nutrient rich."
    },
}

def get_food_info(class_name):
    """
    Retrieve info for a given predicted class.
    Fallback logic for unknown classes.
    """
    # Normalize
    key = class_name
    
    # Direct match
    if key in FOOD_DATABASE:
        return FOOD_DATABASE[key]
    
    # Fuzzy Matching/Heuristics
    lower_key = key.lower()

    if "squash" in lower_key:
         return {
            "veg": "High", "carb": "Medium", "protein": "Low", "is_healthy": True,
            "description": f"Detected ({class_name}): Starchy vegetable, likely healthy."
        }
        
    if "bread" in lower_key or "loaf" in lower_key or "bagel" in lower_key:
         return {
            "veg": "None", "carb": "Very High", "protein": "Low", "is_healthy": False,
            "description": f"Detected ({class_name}): Bread-based, Likely High Carb."
        }

    if "salad" in lower_key or "vegetable" in lower_key or "fruit" in lower_key or "berry" in lower_key or "cabbage" in lower_key:
         return {
            "veg": "High", "carb": "Low", "protein": "Low", "is_healthy": True,
            "description": f"Detected ({class_name}): Likely a healthy plant-based choice."
        }
    
    if "egg" in lower_key or "omelet" in lower_key: # ImageNet doesn't have good egg classes, but just in case
        return {
             "veg": "None", "carb": "Low", "protein": "High", "is_healthy": True, 
             "description": f"Detected ({class_name}): High quality protein."
        }
        
    if "fried" in lower_key or "burger" in lower_key or "cake" in lower_key:
         return {
            "veg": "Low", "carb": "High", "protein": "Low", "is_healthy": False,
            "description": f"Detected ({class_name}): Likely high in processed carbs/fats."
        }

    # Generic Fallback
    return {
        "veg": "Unknown",
        "carb": "Unknown",
        "protein": "Unknown",
        "is_healthy": False,
        "description": f"Detected ({class_name}): Specific nutrient info not in database."
    }
