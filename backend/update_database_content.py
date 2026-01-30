
import json
import os
from disease_database import DISEASE_DATABASE

# 30 New Diseases Data
NEW_DISEASES = {
    "chickenpox": {
        "name": "Chickenpox",
        "type": "Viral Infection",
        "symptoms": ["Itchy blister-like rash", "Fever", "Tiredness", "Loss of appetite", "Headache"],
        "causes": ["Varicella-zoster virus", "Highly contagious airborne transmission", "Contact with fluid from blisters"],
        "prevention": ["Chickenpox vaccine", "Avoiding infected individuals"],
        "when_to_see_doctor": "Severe rash spreading to eyes, dizziness, or shortness of breath."
    },
    "measles": {
        "name": "Measles",
        "type": "Viral Infection",
        "symptoms": ["High fever", "Cough", "Runny nose", "Red watery eyes", "Koplik spots (white spots)", "Full body rash"],
        "causes": ["Measles virus", "Airborne coughs or sneezes"],
        "prevention": ["MMR Vaccine (Measles, Mumps, Rubella)", "Isolation"],
        "when_to_see_doctor": "High fever with rash, confusion, or difficulty breathing."
    },
    "mumps": {
        "name": "Mumps",
        "type": "Viral Infection",
        "symptoms": ["Swollen salivary glands", "Pain while chewing", "Fever", "Headache", "Muscle aches"],
        "causes": ["Mumps virus", "Saliva droplets", "Sharing utensils"],
        "prevention": ["MMR Vaccine", "Good hygiene"],
        "when_to_see_doctor": "Severe pain, swelling in testicles or ovaries, or stiff neck."
    },
    "rubella": {
        "name": "Rubella (German Measles)",
        "type": "Viral Infection",
        "symptoms": ["Mild fever", "Headache", "Runny nose", "Inflamed eyes", "Pink rash starting on face"],
        "causes": ["Rubella virus", "Airborne droplets"],
        "prevention": ["MMR Vaccine"],
        "when_to_see_doctor": "Pregnancy exposure (dangerous for fetus), or severe symptoms."
    },
    "tetanus": {
        "name": "Tetanus (Lockjaw)",
        "type": "Bacterial Infection",
        "symptoms": ["Jaw cramping", "Muscle spasms", "Painful muscle stiffness", "Trouble swallowing"],
        "causes": ["Clostridium tetani bacteria", "Deep cuts or puncture wounds by contaminated objects"],
        "prevention": ["Tetanus vaccine (DTaP, Tdap)", "Wound care"],
        "when_to_see_doctor": "Deep or dirty wound, haven't had booster in 5-10 years."
    },
    "rabies": {
        "name": "Rabies",
        "type": "Viral Infection",
        "symptoms": ["Fever", "Headache", "Excess salivation", "Muscle spasms", "Paralysis", "Confusion"],
        "causes": ["Rabies virus", "Bite from infected animal"],
        "prevention": ["Vaccinate pets", "Rabies vaccine post-exposure"],
        "when_to_see_doctor": "IMMEDIATELY after any animal bite or scratch."
    },
    "malaria": {
        "name": "Malaria",
        "type": "Parasitic Infection",
        "symptoms": ["Shaking chills", "High fever", "Profuse sweating", "Headache", "Nausea"],
        "causes": ["Plasmodium parasite", "Bite of infected Anopheles mosquito"],
        "prevention": ["Mosquito nets", "Insect repellent", "Antimalarial medication"],
        "when_to_see_doctor": "Fever after visiting a malaria-risk area."
    },
    "dengue": {
        "name": "Dengue Fever",
        "type": "Viral Infection",
        "symptoms": ["High fever", "Severe headache", "Pain behind eyes", "Joint and bone pain ('Breakbone fever')"],
        "causes": ["Dengue virus", "Aedes mosquito bite"],
        "prevention": ["Eliminate standing water", "Mosquito repellent", "Protective clothing"],
        "when_to_see_doctor": "Severe abdominal pain, persistent vomiting, bleeding gums."
    },
    "typhoid": {
        "name": "Typhoid Fever",
        "type": "Bacterial Infection",
        "symptoms": ["Prolonged fever", "Fatigue", "Headache", "Nausea", "Abdominal pain", "Rose spots rash"],
        "causes": ["Salmonella Typhi bacteria", "Contaminated food or water"],
        "prevention": ["Typhoid vaccine", "Safe drinking water", "Hygiene"],
        "when_to_see_doctor": "High fever, severe stomach pain, or blood in stool."
    },
    "cholera": {
        "name": "Cholera",
        "type": "Bacterial Infection",
        "symptoms": ["Severe watery diarrhea", "Vomiting", "Leg cramps", "Dehydration", "Shock"],
        "causes": ["Vibrio cholerae bacteria", "Contaminated water or food"],
        "prevention": ["Cholera vaccine", "Drink safe water", "Proper sanitation"],
        "when_to_see_doctor": "Severe diarrhea and signs of dehydration (sunken eyes, dry mouth)."
    },
    "tuberculosis": {
        "name": "Tuberculosis (TB)",
        "type": "Bacterial Infection",
        "symptoms": ["Cough lasting 3+ weeks", "Coughing up blood", "Chest pain", "Weight loss", "Night sweats"],
        "causes": ["Mycobacterium tuberculosis", "Airborne droplets from infected person"],
        "prevention": ["BCG vaccine", "Good ventilation", "Avoiding close contact with active cases"],
        "when_to_see_doctor": "Persistent cough, fever, or coughing up blood."
    },
    "hepatitis_a": {
        "name": "Hepatitis A",
        "type": "Viral Liver Infection",
        "symptoms": ["Fatigue", "Sudden nausea", "Abdominal pain", "Clay-colored bowel movements", "Jaundice (yellow skin/eyes)"],
        "causes": ["Hepatitis A virus", "Contaminated food/water", "Close contact"],
        "prevention": ["Hepatitis A vaccine", "Hand washing", "Food safety"],
        "when_to_see_doctor": "Signs of jaundice or severe vomiting."
    },
    "hepatitis_b": {
        "name": "Hepatitis B",
        "type": "Viral Liver Infection",
        "symptoms": ["Abdominal pain", "Dark urine", "Fever", "Joint pain", "Jaundice", "Fatigue"],
        "causes": ["Hepatitis B virus", "Blood/Body fluids contact (sexual, needles)"],
        "prevention": ["Hepatitis B vaccine", "Safe sex", "Not sharing needles"],
        "when_to_see_doctor": "Suspected exposure or symptoms of liver problems."
    },
    "alzheimers": {
        "name": "Alzheimer's Disease",
        "type": "Neurological Disorder",
        "symptoms": ["Memory loss", "Difficulty planning/solving problems", "Confusion with time/place", "Trouble understanding visual images"],
        "causes": ["Brain cell death", "Plaques and tangles in brain", "Genetics", "Age"],
        "prevention": ["Regular exercise", "Healthy diet", "Mental stimulation", "Social engagement"],
        "when_to_see_doctor": "Memory loss disrupts daily life."
    },
    "parkinsons": {
        "name": "Parkinson's Disease",
        "type": "Neurological Disorder",
        "symptoms": ["Tremors", "Slowed movement (bradykinesia)", "Rigid muscles", "Impaired posture/balance", "Loss of automatic movements"],
        "causes": ["Loss of dopamine-producing neurons", "Genetics", "Environmental triggers"],
        "prevention": ["Regular aerobic exercise", "Caffeine (some studies suggest benefit)"],
        "when_to_see_doctor": "Tremors or movement difficulties interfere with daily tasks."
    },
    "epilepsy": {
        "name": "Epilepsy",
        "type": "Neurological Disorder",
        "symptoms": ["Seizures", "Temporary confusion", "Staring spell", "Uncontrollable jerking movements", "Loss of consciousness"],
        "causes": ["Genetic influence", "Head trauma", "Brain conditions", "Infectious diseases"],
        "prevention": ["Prevent head injuries", "Manage risk factors for stroke/heart disease"],
        "when_to_see_doctor": "First seizure, or seizure lasts > 5 minutes."
    },
    "multiple_sclerosis": {
        "name": "Multiple Sclerosis (MS)",
        "type": "Autoimmune Disease",
        "symptoms": ["Numbness or weakness in limbs", "Electric-shock sensations", "Tremor", "Vision problems", "Fatigue"],
        "causes": ["Immune system attacks myelin sheath", "Genetics", "Environmental factors"],
        "prevention": ["Vitamin D adequacy", "No smoking"],
        "when_to_see_doctor": "Unexplained vision loss, weakness, or balance problems."
    },
    "psoriasis": {
        "name": "Psoriasis",
        "type": "Autoimmune Skin Disease",
        "symptoms": ["Red patches of skin with thick scales", "Dry, cracked skin", "Itching, burning, soreness", "Thickened nails"],
        "causes": ["Immune system dysfunction", "Genetics", "Triggers (stress, cold, injury)"],
        "prevention": ["Avoid triggers", "Moisturize", "Manage stress"],
        "when_to_see_doctor": "Widespread, painful, or unsightly discomfort."
    },
    "eczema": {
        "name": "Eczema (Atopic Dermatitis)",
        "type": "Skin Condition",
        "symptoms": ["Dry skin", "Itching (can be severe)", "Red to brownish-gray patches", "Small raised bumps", "Cracked skin"],
        "causes": ["Gene variation affecting skin barrier", "Immune system dysfunction", "Environmental triggers"],
        "prevention": ["Moisturize daily", "Use gentle soaps", "Identify and avoid triggers"],
        "when_to_see_doctor": "Sleep is affected, skin infection signs (pus, yellow scabs)."
    },
    "acne": {
        "name": "Acne",
        "type": "Skin Condition",
        "symptoms": ["Whiteheads", "Blackheads", "Small red bumps (papules)", "Pimples (pustules)", "Large, painful lumps"],
        "causes": ["Excess oil production", "Hair follicles clogged", "Bacteria", "Hormonal changes"],
        "prevention": ["Wash face twice daily", "Non-comedogenic products", "Avoid touching face"],
        "when_to_see_doctor": "Severe acne, scars developing, or emotional distress."
    },
    "conjunctivitis": {
        "name": "Conjunctivitis (Pink Eye)",
        "type": "Eye Infection/Inflammation",
        "symptoms": ["Redness in one or both eyes", "Itchiness", "Gritty feeling", "Discharge forming crust", "Tearing"],
        "causes": ["Viruses", "Bacteria", "Allergens", "Chemical splash"],
        "prevention": ["Hand washing", "Avoid touching eyes", "Don't share hygiene items"],
        "when_to_see_doctor": "Eye pain, light sensitivity, blurred vision, or intense redness."
    },
    "cataracts": {
        "name": "Cataracts",
        "type": "Eye Condition",
        "symptoms": ["Clouded, blurred or dim vision", "Increasing difficulty with vision at night", "Sensitivity to light", "Fading yellow of colors"],
        "causes": ["Aging", "Injury", "Diabetes", "Excessive sunlight exposure"],
        "prevention": ["Regular eye exams", "Wear sunglasses", "Quit smoking"],
        "when_to_see_doctor": "Changes in vision (double vision, sudden flashes)."
    },
    "glaucoma": {
        "name": "Glaucoma",
        "type": "Eye Condition",
        "symptoms": ["Patchy blind spots (side or central)", "Tunnel vision", "Severe headache", "Eye pain", "Blurred vision"],
        "causes": ["High eye pressure damaging optic nerve", "Genetics", "Medical conditions"],
        "prevention": ["Regular eye exams", "Eye protection", "Exercise"],
        "when_to_see_doctor": "Sudden severe eye pain, headache, nausea, and blurred vision (Emergency)."
    },
    "ear_infection": {
        "name": "Otitis Media (Ear Infection)",
        "type": "Infection",
        "symptoms": ["Ear pain", "Tugging at ear (children)", "Trouble sleeping", "Hearing loss", "Fluid drainage"],
        "causes": ["Bacteria or virus (often after cold/flu)", "Eustachian tube swelling"],
        "prevention": ["Flu vaccine", "Hand washing", "Avoid smoke exposure"],
        "when_to_see_doctor": "Symptoms last >1 day, severe pain, or discharge from ear."
    },
    "sinusitis": {
        "name": "Sinusitis (Sinus Infection)",
        "type": "Infection/Inflammation",
        "symptoms": ["Thick yellow/green mucus", "Blocked nose", "Pain around eyes/cheeks/nose", "Headache", "Reduced smell"],
        "causes": ["Common cold", "Allergies", "Nasal polyps", "Deviated septum"],
        "prevention": ["Avoid upper respiratory infections", "Manage allergies", "Humidifier"],
        "when_to_see_doctor": "Symptoms > 10 days, high fever, or swelling around eyes."
    },
    "tonsillitis": {
        "name": "Tonsillitis",
        "type": "Infection",
        "symptoms": ["Red swollen tonsils", "White/yellow patches on tonsils", "Sore throat", "Difficult swallowing", "Fever"],
        "causes": ["Viruses (most common)", "Bacterial (Strep throat)"],
        "prevention": ["Good hygiene", "Avoid sharing utensils"],
        "when_to_see_doctor": "Sore throat > 24-48 hours, painful swallowing, or extreme weakness."
    },
    "kidney_stones": {
        "name": "Kidney Stones",
        "type": "Urinary Tract Condition",
        "symptoms": ["Severe sharp pain in side/back", "Pain radiating to lower abdomen", "Pain on urination", "Pink/red/brown urine"],
        "causes": ["Dehydration", "Diet (high sodium/sugar)", "Obesity", "Digestive diseases"],
        "prevention": ["Drink water all day", "Eat fewer oxalate-rich foods", "Low salt diet"],
        "when_to_see_doctor": "Severe pain (can't sit still), nausea/vomiting, or fever/chills."
    },
    "appendicitis": {
        "name": "Appendicitis",
        "type": "Emergency Condition",
        "symptoms": ["Sudden pain on right side of lower abdomen", "Pain worsens with movement", "Nausea/vomiting", "Loss of appetite", "Fever"],
        "causes": ["Blockage in lining of appendix", "Infection"],
        "prevention": ["High fiber diet (possibly)"],
        "when_to_see_doctor": "Severe abdominal pain (Emergency - requires immediate attention)."
    },
    "ulcerative_colitis": {
        "name": "Ulcerative Colitis",
        "type": "Inflammatory Bowel Disease",
        "symptoms": ["Diarrhea (often with blood/pus)", "Abdominal pain/cramping", "Rectal pain", "Urgency to defecate", "Weight loss"],
        "causes": ["Immune system malfunction", "Heredity", "Environment"],
        "prevention": ["Unknown", "Stress management may reduce flares"],
        "when_to_see_doctor": "Persistent change in bowel habits, blood in stool, or unexplained fever."
    },
    "crohns_disease": {
        "name": "Crohn's Disease",
        "type": "Inflammatory Bowel Disease",
        "symptoms": ["Diarrhea", "Fever", "Fatigue", "Abdominal pain/cramping", "Blood in stool", "Mouth sores"],
        "causes": ["Immune system heredity", "Exaggerated immune response"],
        "prevention": ["Stop smoking", "Healthy diet", "Stress management"],
        "when_to_see_doctor": "Persistent changes in bowel habits, blood in stool, or unexplained weight loss."
    }
}

def update_database():
    print("Updating database...")
    
    # 1. Update Existing
    updated_db = {}
    for key, data in DISEASE_DATABASE.items():
        if 'treatments' in data:
            del data['treatments']
        updated_db[key] = data
    
    print(f"Processed {len(updated_db)} existing diseases (removed treatments).")
    
    # 2. Add New
    for key, data in NEW_DISEASES.items():
        # Ensure no treatments key just in case
        if 'treatments' in data:
            del data['treatments']
        updated_db[key] = data
        
    print(f"Added {len(NEW_DISEASES)} new diseases.")
    print(f"Total diseases: {len(updated_db)}")
    
    # 3. Write to file
    content = '"""\nManual Disease Database\nUpdated with 30 new diseases and removed treatments.\n"""\n\n'
    content += "DISEASE_DATABASE = " + json.dumps(updated_db, indent=4)
    
    with open("disease_database.py", "w", encoding="utf-8") as f:
        f.write(content)
        
    print("Successfully wrote to disease_database.py")

if __name__ == "__main__":
    update_database()
