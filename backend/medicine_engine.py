
import json
import os
from typing import List, Dict, Optional, Tuple

MEDICINE_DB_PATH = os.path.join(os.path.dirname(__file__), "medicine_data.json")

class MedicineEngine:
    def __init__(self):
        self.medicines = self._load_medicines()
        print(f"MedicineEngine loaded {len(self.medicines)} medicines.")

    def _load_medicines(self) -> List[Dict]:
        if not os.path.exists(MEDICINE_DB_PATH):
            return []
        with open(MEDICINE_DB_PATH, 'r') as f:
            return json.load(f)

    def search_medicine(self, query: str) -> List[Dict]:
        """Search for medicines by name or alias."""
        query = query.lower().strip()
        results = []
        for med in self.medicines:
            if query in med['name'].lower():
                results.append(med)
                continue
            for alias in med['aliases']:
                if query in alias.lower():
                    results.append(med)
                    break
        return results

    def get_medicine_info(self, medicine_name: str) -> Optional[Dict]:
        """Get full info for a specific medicine."""
        results = self.search_medicine(medicine_name)
        if results:
            return results[0] # Return best match
        return None

    def check_interaction(self, med1_name: str, med2_name: str) -> Dict:
        """Check for interactions between two medicines."""
        med1 = self.get_medicine_info(med1_name)
        med2 = self.get_medicine_info(med2_name)

        if not med1 or not med2:
            return {
                "found": False,
                "message": f"Could not find information for one or both medicines: {med1_name if not med1 else ''} {med2_name if not med2 else ''}"
            }

        # Check explicitly listed interactions
        interaction_found = False
        details = []

        # Check med1 interactions
        for interaction in med1.get('interactions', []):
            if med2['name'].lower() in interaction.lower() or any(alias.lower() in interaction.lower() for alias in med2['aliases']):
                interaction_found = True
                details.append(f"{med1['name']} may interact with {interaction}")

        # Check med2 interactions
        for interaction in med2.get('interactions', []):
             if med1['name'].lower() in interaction.lower() or any(alias.lower() in interaction.lower() for alias in med1['aliases']):
                interaction_found = True
                details.append(f"{med2['name']} may interact with {interaction}")

        # General class checks (simple logic for now)
        if med1.get('type') == med2.get('type'):
             details.append(f"Both are {med1['type']}. Taking them together might increase side effects.")

        return {
            "found": True,
            "interaction_detected": interaction_found or len(details) > 0,
            "details": details if details else ["No specific interaction found in my database, but always consult a doctor."]
        }
