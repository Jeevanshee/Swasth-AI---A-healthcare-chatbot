"""
Symptom Checker - Manual Mode
Uses manual disease database for symptom checking.
"""

from typing import List, Dict
from disease_database import search_by_symptoms, DISEASE_DATABASE


class SymptomChecker:
    def __init__(self):
        """Initialize Symptom Checker with manual database."""
        self.database = DISEASE_DATABASE
        print(f"SymptomChecker loaded {len(self.database)} diseases from manual database.")
        
        # Default advice
        self.default_advice = "Monitor your symptoms. Stay hydrated and rest. If symptoms worsen or persist, consult a healthcare provider immediately."
        import random
        self.random = random
        self.empathetic_advice_openers = [
            "It sounds like you're going through a tough time with these symptoms. ",
            "I'm sorry to hear you're not feeling well. ",
            "Dealing with these symptoms must be uncomfortable. ",
            "Your health is important, and I understand these specific symptoms can be worrying. "
        ]

    def check_symptoms(self, symptoms: List[str]) -> Dict:
        """
        Analyzes a list of symptoms and returns potential conditions with detailed information.
        
        Args:
            symptoms: List of symptom strings
            
        Returns:
            Dictionary with possible conditions, detailed advice, and disclaimer
        """
        if not symptoms:
            return {
                "possible_conditions": [],
                "advice": "Please provide symptoms to check so I can help you.",
                "disclaimer": "This is an AI-based checker and not a substitute for professional medical advice."
            }
        
        # Search for matching diseases
        results = search_by_symptoms(symptoms)
        
        if not results:
            return {
                "possible_conditions": [],
                "advice": "I couldn't find matching conditions for these specific symptoms in my database. It's always best to consult a medical professional for an accurate diagnosis when things are unclear.",
                "disclaimer": "This is an AI-based checker and not a substitute for professional medical advice."
            }
        
        # Get top 5 matches
        top_matches = results[:5]
        
        # Build detailed response
        conditions_list = []
        detailed_info = []
        
        for match in top_matches:
            disease_name = match['disease']
            disease_info = match['info']
            matched_count = match['score']
            
            conditions_list.append(disease_name)
            
            # Build detailed information for each condition
            detail = {
                "name": disease_name,
                "type": disease_info['type'],
                "matched_symptoms_count": matched_count,
                "all_symptoms": disease_info['symptoms'][:7],  # Show top 7 symptoms
                "causes": disease_info['causes'][:5],  # Show top 5 causes
                "treatments": disease_info.get('treatments', disease_info.get('prevention', []))[:5],  # Show treatments or prevention
                "when_to_see_doctor": disease_info['when_to_see_doctor']
            }
            detailed_info.append(detail)
        
        # Generate advice based on top match
        top_condition = top_matches[0]['info']
        
        # Add empathetic opener
        opener = self.random.choice(self.empathetic_advice_openers)
        advice = f"{opener}Based on your symptoms, you may have {top_matches[0]['disease']}. "
        advice += f"{top_condition['when_to_see_doctor']} "
        advice += f"{self.default_advice}"
        
        return {
            "possible_conditions": conditions_list,
            "detailed_info": detailed_info,
            "advice": advice,
            "disclaimer": "This is an AI-based symptom checker and not a substitute for professional medical advice, diagnosis, or treatment. Always consult with a qualified healthcare provider."
        }
    
    def get_disease_by_name(self, disease_name: str) -> Dict:
        """
        Get detailed information about a specific disease.
        
        Args:
            disease_name: Name of the disease
            
        Returns:
            Dictionary with disease information or None
        """
        disease_key = disease_name.lower().strip()
        
        # Direct match
        if disease_key in self.database:
            return self.database[disease_key]
        
        # Partial match
        for key, info in self.database.items():
            if disease_key in key or key in disease_key:
                return info
            if disease_key in info['name'].lower():
                return info
        
        return None
