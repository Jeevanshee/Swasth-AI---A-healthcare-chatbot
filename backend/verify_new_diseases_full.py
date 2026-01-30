
import requests
import json
import time

BASE_URL = "http://localhost:8000/symptom_check"

TEST_CASES = [
    {
        "disease": "Typhoid Fever",
        "symptoms": ["Prolonged high fever", "Rose-colored rash", "Abdominal pain"]
    },
    {
        "disease": "Cholera",
        "symptoms": ["Severe watery diarrhea", "Leg cramps", "Dehydration"]
    },
    {
        "disease": "Impetigo",
        "symptoms": ["Red sores that rupture", "Oozing honey-colored crusts"]
    },
    {
        "disease": "Scabies",
        "symptoms": ["Intense itching", "Thin irregular burrow tracks on skin"]
    },
    {
        "disease": "Irritable Bowel Syndrome (IBS)",
        "symptoms": ["Abdominal pain", "Bloating", "Mucus in stool"]
    },
    {
        "disease": "ALS",
        "symptoms": ["Muscle weakness", "Tripping and falling", "Slurred speech"]
    },
     {
        "disease": "Sleep Apnea",
        "symptoms": ["Loud snoring", "Gasping for air during sleep"]
    },
     {
        "disease": "Prostate Cancer",
        "symptoms": ["Trouble urinating", "Blood in semen", "Erectile dysfunction"]
    }
]

def run_tests():
    print(f"Testing {len(TEST_CASES)} new diseases against {BASE_URL}...\n")
    passed = 0
    
    for test in TEST_CASES:
        payload = {"symptoms": test["symptoms"]}
        print(f"Testing for: {test['disease']}")
        print(f"  Symptoms: {test['symptoms']}")
        
        try:
            response = requests.post(BASE_URL, json=payload)
            if response.status_code == 200:
                data = response.json()
                conditions = data.get("possible_conditions", [])
                
                # Check if the expected disease is in the top 3 results
                found = False
                for cond in conditions[:3]:
                    if test["disease"].lower() in cond.lower() or cond.lower() in test["disease"].lower():
                         found = True
                         break
                
                if found:
                    print(f"  [PASS] Success: Found '{test['disease']}' in top results.")
                    passed += 1
                else:
                    print(f"  [FAIL] Failure: '{test['disease']}' not found in top results: {conditions[:3]}")
                    
            else:
                 print(f"  [ERR] API ERROR: {response.status_code}")
                 
        except Exception as e:
            print(f"  [EXC] EXCEPTION: {e}")
        
        print("-" * 40)

    print(f"\nSummary: {passed}/{len(TEST_CASES)} tests passed.")

if __name__ == "__main__":
    run_tests()
