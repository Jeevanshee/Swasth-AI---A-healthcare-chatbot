from symptom_checker import SymptomChecker

checker = SymptomChecker()
print(f"Total diseases: {len(checker.database)}")

# Test searching for a new disease
symptoms = ["widespread muscle pain", "brain fog", "fatigue"]
print(f"Checking symptoms: {symptoms}")
result = checker.check_symptoms(symptoms)

print("Possible conditions:")
for c in result['possible_conditions']:
    print(f"- {c}")

if "Fibromyalgia" in result['possible_conditions']:
    print("SUCCESS: Fibromyalgia found!")
else:
    print("FAILURE: Fibromyalgia not found.")
