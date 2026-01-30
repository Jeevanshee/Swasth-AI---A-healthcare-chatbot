from symptom_checker import SymptomChecker
from diet_engine import DietEngine

def verify_all():
    checker = SymptomChecker()
    diet = DietEngine()
    
    print("\n--- Testing Symptom Checker (New Diseases) ---")
    
    # Test cases for new genital diseases
    test_cases = [
        (["painful urination", "penis discharge"], "Chlamydia"),
        (["painful blisters", "genital sores"], "Genital Herpes"),
        (["vaginal itching", "white discharge"], "Yeast Infection"),
        (["swollen lymph nodes", "genital ulcer"], "Syphilis"),
    ]
    
    for symptoms, expected in test_cases:
        result = checker.check_symptoms(symptoms)
        conditions = result['possible_conditions']
        found = any(expected in c for c in conditions)
        print(f"Symptoms: {symptoms}")
        print(f"Top Result: {conditions[0] if conditions else 'None'}")
        print(f"Contains '{expected}'? {'YES' if found else 'NO'}")
        print("-" * 30)

    print("\n--- Testing Diet Plans (New Deficiencies) ---")
    
    # Test B12
    b12_veg = diet.get_diet_plan("b12 deficiency", check_veg=True)
    b12_non = diet.get_diet_plan("b12 deficiency", check_veg=False)
    
    print(f"B12 Veg Plan Found: {'YES' if b12_veg else 'NO'}")
    if b12_veg: print(f"Key Food: {b12_veg['allowed_foods'][0]}")
    
    print(f"B12 Non-Veg Plan Found: {'YES' if b12_non else 'NO'}")
    if b12_non: print(f"Key Food: {b12_non['allowed_foods'][0]}")

    # Test Calcium
    calc_veg = diet.get_diet_plan("calcium deficiency", check_veg=True)
    print(f"\nCalcium Veg Plan Found: {'YES' if calc_veg else 'NO'}")
    if calc_veg: print(f"Key Food: {calc_veg['allowed_foods'][0]}")

    # Test New Additions
    for deficiency in ["vitamin k", "vitamin c", "iodine", "protein"]:
        plan_veg = diet.get_diet_plan(f"{deficiency} deficiency", check_veg=True)
        plan_non = diet.get_diet_plan(f"{deficiency} deficiency", check_veg=False)
        print(f"\n{deficiency.title()} Veg Plan Found: {'YES' if plan_veg else 'NO'}")
        if plan_veg: print(f"Key Food: {plan_veg['allowed_foods'][0]}")
        print(f"{deficiency.title()} Non-Veg Plan Found: {'YES' if plan_non else 'NO'}")


if __name__ == "__main__":
    verify_all()
