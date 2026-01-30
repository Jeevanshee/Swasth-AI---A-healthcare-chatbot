class DietEngine:
    def __init__(self):
        self.diet_database = {}
        self.load_database()

    def load_database(self):
        import json
        import os
        
        file_path = os.path.join(os.path.dirname(__file__), "data", "diet_plans.json")
        try:
            if os.path.exists(file_path):
                with open(file_path, 'r', encoding='utf-8') as f:
                    self.diet_database = json.load(f)
                print(f"DietEngine loaded {len(self.diet_database)} diet plans from JSON.")
            else:
                print("Warning: diet_plans.json not found. DietEngine empty.")
        except Exception as e:
            print(f"Error loading diet database: {e}")

    def get_diet_plan(self, condition_query: str, check_veg: bool = False, goal_type: str = "health", target_kg: float = 0.0):
        """Find a diet plan matching the condition query and preference."""
        condition_query = condition_query.lower().strip()
        
        best_match = None
        
        # 1. Direct/Fuzzy Search in Database
        # Check against keys and names in the loaded database
        for key, data in self.diet_database.items():
            if condition_query == key or condition_query in key or key in condition_query:
                best_match = key
                break
            if condition_query in data['name'].lower():
                best_match = key
                break
        
        # 2. Fallback to hardcoded keywords if no match found (for common aliases)
        if not best_match:
            if "sugar" in condition_query:
                best_match = "diabetes"
            elif "bp" in condition_query or "pressure" in condition_query:
                best_match = "hypertension"
            elif "fat" in condition_query and "loss" not in condition_query: # Avoid "weight loss" overlapping
                 best_match = "high_cholesterol"
            elif "weight" in condition_query or "loss" in condition_query:
                best_match = "weight_loss"
            elif "muscle" in condition_query or "gain" in condition_query or "gym" in condition_query:
                best_match = "muscle_gain"
        
        if best_match and best_match in self.diet_database:
            data = self.diet_database[best_match]
            preference = "veg" if check_veg else "non_veg"
            
            # Handle cases where the JSON might not have separate veg/non_veg keys if generated simply,
            # but our generator DOES create them.
            # Safety check:
            if "plans" in data and preference in data["plans"]:
                specific_plan = data["plans"][preference]
            else:
                # Fallback if structure is slightly different (shouldn't be with our generator)
                # Just take the first available plan or return error
                return {"error": "Diet plan details missing for this preference."}
            
            # Dynamic Goal Logic (Preserve existing logic)
            dynamic_guideline = data.get("weight_guideline", "Maintain healthy weight")
            dynamic_tips = data.get("tips", []).copy()
            dynamic_warning = None

            if goal_type == "lose" and target_kg > 0:
                # Calorie Math (approx 7700 kcal = 1kg fat)
                daily_deficit = (target_kg * 7700) / 7
                dynamic_guideline = f"Target: Lose {target_kg}kg/week. Required Deficit: ~{int(daily_deficit)} kcal/day."
                
                if target_kg > 1.0:
                    dynamic_warning = "⚠️ CAUTION: Losing >1kg/week can be unsafe and result in muscle loss."
                    dynamic_tips.insert(0, "Consult a doctor before attempting rapid weight loss.")

            elif goal_type == "gain" and target_kg > 0:
                daily_surplus = (target_kg * 7700) / 7
                dynamic_guideline = f"Target: Gain {target_kg}kg/week. Required Surplus: ~{int(daily_surplus)} kcal/day."
                
                if target_kg > 1.0:
                    dynamic_warning = "⚠️ CAUTION: Gaining >1kg/week often results in excessive fat gain, not muscle."
                    dynamic_tips.insert(0, "Prioritize resistance training to ensure weight gain is muscle, not fat.")
            
            # Construct flattened response
            return {
                "name": data["name"],
                "focus": data.get("focus", "Healthy Diet"),
                "weight_guideline": dynamic_guideline,
                "warning": dynamic_warning,
                "tips": dynamic_tips,
                "preference": "Vegetarian" if check_veg else "Non-Vegetarian",
                "allowed_foods": specific_plan.get("allowed_foods", []),
                "avoid_foods": specific_plan.get("avoid_foods", []),
                "meal_plan": specific_plan.get("meal_plan", {})
            }
            
        return None

    def get_all_conditions(self):
        """Return list of all available diet plans."""
        return [data['name'] for data in self.diet_database.values()]
