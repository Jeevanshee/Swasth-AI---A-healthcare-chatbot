"""
Properly add 30 new diseases to the database
This script will insert the new diseases before the closing brace of DISEASE_DATABASE
"""

# The 30 new diseases to add (condensed for file size)
new_diseases_dict = {
    "shingles": {
        "name": "Shingles (Herpes Zoster)",
        "type": "Viral Infectious Disease",
        "symptoms": ["Painful rash with blisters", "Burning, tingling", "Pain on one side", "Fever", "Headache", "Fatigue"],
        "causes": ["Reactivation of chickenpox virus", "Weakened immune system", "Age over 50", "Stress"],
        "treatments": ["Antiviral medications", "Pain relievers", "Topical creams", "Cool compresses"],
        "prevention": ["Shingles vaccine for adults 50+", "Maintain healthy immune system"],
        "when_to_see_doctor": "See a doctor immediately if you suspect shingles, especially if near eyes."
    },
    "hepatitis_c": {
        "name": "Hepatitis C",
        "type": "Viral Liver Infection",
        "symptoms": ["Often no symptoms initially", "Fatigue", "Fever", "Nausea", "Abdominal pain", "Dark urine", "Jaundice"],
        "causes": ["Hepatitis C virus", "Blood-to-blood contact", "Sharing needles", "Blood transfusions before 1992"],
        "treatments": ["Direct-acting antiviral medications", "Treatment 8-12 weeks", "Cure rate over 95%", "Avoid alcohol"],
        "prevention": ["Don't share needles", "Ensure sterile equipment for tattoos", "Practice safe sex"],
        "when_to_see_doctor": "Get tested if you've ever injected drugs or received blood transfusion before 1992."
    },
    "mumps": {
        "name": "Mumps",
        "type": "Viral Infectious Disease",
        "symptoms": ["Swollen salivary glands", "Fever", "Headache", "Muscle aches", "Fatigue", "Pain while chewing"],
        "causes": ["Mumps virus", "Respiratory droplets", "Lack of vaccination"],
        "treatments": ["No specific treatment", "Rest and isolation", "Fluids", "Soft foods", "Pain relievers"],
        "prevention": ["MMR vaccine (2 doses)", "Avoid close contact with infected persons"],
        "when_to_see_doctor": "See a doctor if you suspect mumps. Seek immediate care for severe headache."
    },
    "rubella": {
        "name": "Rubella (German Measles)",
        "type": "Viral Infectious Disease",
        "symptoms": ["Mild fever", "Rash starting on face", "Swollen lymph nodes", "Headache", "Runny nose", "Joint pain"],
        "causes": ["Rubella virus", "Airborne transmission", "Lack of vaccination"],
        "treatments": ["No specific treatment", "Rest", "Fever reducers", "Fluids", "Avoid pregnant women"],
        "prevention": ["MMR vaccine", "Pregnant women should ensure immunity"],
        "when_to_see_doctor": "See a doctor if you suspect rubella, especially if pregnant."
    },
    "tetanus": {
        "name": "Tetanus (Lockjaw)",
        "type": "Bacterial Infectious Disease",
        "symptoms": ["Jaw cramping", "Muscle stiffness", "Painful spasms", "Difficulty swallowing", "Seizures", "Fever"],
        "causes": ["Clostridium tetani bacteria", "Enters through wounds", "Puncture wounds", "Lack of vaccination"],
        "treatments": ["Tetanus immune globulin", "Antibiotics", "Wound care", "Muscle relaxants", "Hospitalization"],
        "prevention": ["Tetanus vaccination", "Booster every 10 years", "Clean wounds thoroughly"],
        "when_to_see_doctor": "Seek emergency care for tetanus symptoms or deep/dirty wounds."
    },
    "arrhythmia": {
        "name": "Cardiac Arrhythmia",
        "type": "Heart Rhythm Disorder",
        "symptoms": ["Irregular heartbeat", "Fluttering in chest", "Dizziness", "Shortness of breath", "Chest pain", "Fainting"],
        "causes": ["Coronary artery disease", "High blood pressure", "Heart attack", "Electrolyte imbalances", "Excessive caffeine"],
        "treatments": ["Medications (beta-blockers)", "Blood thinners", "Cardioversion", "Pacemaker", "Lifestyle changes"],
        "prevention": ["Heart-healthy lifestyle", "Limit caffeine and alcohol", "Don't smoke", "Manage stress"],
        "when_to_see_doctor": "Seek emergency care for chest pain or severe shortness of breath."
    },
    "cardiomyopathy": {
        "name": "Cardiomyopathy",
        "type": "Heart Muscle Disease",
        "symptoms": ["Shortness of breath", "Fatigue", "Swelling in legs", "Bloating", "Dizziness", "Chest pain"],
        "causes": ["Genetic factors", "High blood pressure", "Heart valve problems", "Excessive alcohol"],
        "treatments": ["Medications", "Implanted devices", "Surgery", "Lifestyle changes", "Cardiac rehabilitation"],
        "prevention": ["Healthy lifestyle", "Control blood pressure", "Maintain healthy weight"],
        "when_to_see_doctor": "See a doctor for shortness of breath or unexplained fatigue."
    },
    "pericarditis": {
        "name": "Pericarditis",
        "type": "Heart Inflammation",
        "symptoms": ["Sharp chest pain", "Pain improves sitting up", "Shortness of breath", "Fever", "Weakness"],
        "causes": ["Viral infection", "Bacterial infection", "Heart attack", "Autoimmune disorders", "Trauma"],
        "treatments": ["NSAIDs", "Colchicine", "Corticosteroids", "Rest", "Treat underlying cause"],
        "prevention": ["Prompt treatment of infections"],
        "when_to_see_doctor": "Seek immediate care for chest pain with fever."
    },
    "pleurisy": {
        "name": "Pleurisy",
        "type": "Respiratory Inflammation",
        "symptoms": ["Sharp chest pain worse with breathing", "Shortness of breath", "Cough", "Fever"],
        "causes": ["Viral infection", "Bacterial pneumonia", "Autoimmune disorders", "Chest injury"],
        "treatments": ["Treat underlying cause", "Pain relievers", "Antibiotics if bacterial", "Rest"],
        "prevention": ["Prevent respiratory infections", "Get vaccinated", "Don't smoke"],
        "when_to_see_doctor": "See a doctor for chest pain with fever or difficulty breathing."
    },
    "pneumothorax": {
        "name": "Pneumothorax (Collapsed Lung)",
        "type": "Respiratory Emergency",
        "symptoms": ["Sudden chest pain", "Shortness of breath", "Rapid breathing", "Rapid heart rate", "Fatigue"],
        "causes": ["Chest injury", "Lung disease", "Ruptured air blisters", "Smoking"],
        "treatments": ["Observation for small cases", "Needle aspiration", "Chest tube", "Surgery for recurrent"],
        "prevention": ["Don't smoke", "Avoid high altitudes if at risk"],
        "when_to_see_doctor": "Seek emergency care for sudden chest pain and shortness of breath."
    },
    "pulmonary_fibrosis": {
        "name": "Pulmonary Fibrosis",
        "type": "Chronic Lung Disease",
        "symptoms": ["Shortness of breath", "Dry cough", "Fatigue", "Weight loss", "Aching muscles", "Clubbing of fingertips"],
        "causes": ["Often unknown", "Exposure to toxins", "Radiation therapy", "Certain medications", "Autoimmune diseases"],
        "treatments": ["Medications to slow progression", "Oxygen therapy", "Pulmonary rehabilitation", "Lung transplant"],
        "prevention": ["Avoid lung toxins", "Don't smoke", "Use protective equipment"],
        "when_to_see_doctor": "See a doctor for persistent shortness of breath or chronic cough."
    },
    "appendicitis": {
        "name": "Appendicitis",
        "type": "Surgical Emergency",
        "symptoms": ["Pain near navel shifting to lower right abdomen", "Pain worsens with movement", "Nausea", "Fever", "Abdominal swelling"],
        "causes": ["Blockage of appendix", "Infection", "Inflammatory bowel disease"],
        "treatments": ["Emergency appendectomy", "Antibiotics", "IV fluids", "Pain management"],
        "prevention": ["High-fiber diet may reduce risk"],
        "when_to_see_doctor": "Seek emergency care for severe abdominal pain in lower right abdomen."
    },
    "hemorrhoids": {
        "name": "Hemorrhoids",
        "type": "Vascular Condition",
        "symptoms": ["Painless bleeding during bowel movements", "Itching", "Pain", "Swelling around anus"],
        "causes": ["Straining during bowel movements", "Chronic constipation", "Sitting long periods", "Pregnancy", "Obesity"],
        "treatments": ["High-fiber diet", "Stool softeners", "Sitz baths", "Creams", "Surgery for severe"],
        "prevention": ["Eat high-fiber foods", "Drink water", "Don't strain", "Exercise regularly"],
        "when_to_see_doctor": "See a doctor for persistent bleeding or severe pain."
    },
    "peptic_ulcer": {
        "name": "Peptic Ulcer Disease",
        "type": "Digestive Disorder",
        "symptoms": ["Burning stomach pain", "Bloating", "Heartburn", "Nausea", "Pain between meals", "Dark stools if bleeding"],
        "causes": ["H. pylori infection", "Long-term NSAID use", "Excess stomach acid", "Smoking", "Alcohol"],
        "treatments": ["Antibiotics for H. pylori", "Proton pump inhibitors", "H2 blockers", "Antacids"],
        "prevention": ["Avoid NSAIDs or take with food", "Limit alcohol", "Don't smoke"],
        "when_to_see_doctor": "See a doctor for persistent stomach pain. Emergency care for bloody stools."
    },
    "cirrhosis": {
        "name": "Liver Cirrhosis",
        "type": "Chronic Liver Disease",
        "symptoms": ["Fatigue", "Easy bruising", "Itchy skin", "Jaundice", "Fluid in abdomen", "Swelling in legs"],
        "causes": ["Chronic alcohol abuse", "Hepatitis B or C", "Fatty liver disease", "Autoimmune hepatitis"],
        "treatments": ["Treat underlying cause", "Stop alcohol", "Medications", "Low-sodium diet", "Liver transplant"],
        "prevention": ["Drink alcohol in moderation or not at all", "Maintain healthy weight", "Get vaccinated for hepatitis B"],
        "when_to_see_doctor": "See a doctor for persistent fatigue or jaundice."
    },
    "addisons_disease": {
        "name": "Addison's Disease",
        "type": "Endocrine Disorder",
        "symptoms": ["Extreme fatigue", "Weight loss", "Darkening of skin", "Low blood pressure", "Salt craving", "Nausea"],
        "causes": ["Autoimmune destruction of adrenal glands", "Tuberculosis", "Genetic factors"],
        "treatments": ["Hormone replacement therapy", "Lifelong medication", "Wear medical alert bracelet"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "See a doctor for persistent fatigue or skin darkening."
    },
    "cushings_syndrome": {
        "name": "Cushing's Syndrome",
        "type": "Endocrine Disorder",
        "symptoms": ["Weight gain (upper body)", "Rounded face", "Fatty hump between shoulders", "Purple stretch marks", "Thinning skin"],
        "causes": ["Long-term corticosteroid use", "Pituitary tumor", "Adrenal tumor"],
        "treatments": ["Reduce corticosteroid use", "Surgery to remove tumor", "Radiation therapy"],
        "prevention": ["Use corticosteroids only as prescribed"],
        "when_to_see_doctor": "See a doctor for unexplained weight gain or easy bruising."
    },
    "peripheral_neuropathy": {
        "name": "Peripheral Neuropathy",
        "type": "Nerve Disorder",
        "symptoms": ["Numbness or tingling in hands/feet", "Sharp burning pain", "Extreme sensitivity", "Muscle weakness"],
        "causes": ["Diabetes", "Alcoholism", "Vitamin deficiencies", "Infections", "Autoimmune diseases"],
        "treatments": ["Treat underlying condition", "Pain medications", "Physical therapy", "Topical treatments"],
        "prevention": ["Manage diabetes", "Avoid excessive alcohol", "Eat balanced diet"],
        "when_to_see_doctor": "See a doctor for persistent tingling or pain in hands or feet."
    },
    "bells_palsy": {
        "name": "Bell's Palsy",
        "type": "Neurological Disorder",
        "symptoms": ["Sudden weakness on one side of face", "Drooping face", "Difficulty closing eye", "Drooling", "Loss of taste"],
        "causes": ["Exact cause unknown", "Viral infection", "Inflammation of facial nerve"],
        "treatments": ["Corticosteroids", "Antiviral medications", "Eye care", "Physical therapy", "Most recover in 3-6 months"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "See a doctor immediately for sudden facial weakness. Rule out stroke."
    },
    "vertigo": {
        "name": "Vertigo (BPPV)",
        "type": "Balance Disorder",
        "symptoms": ["Sensation of spinning", "Dizziness", "Balance problems", "Nausea", "Triggered by head movements"],
        "causes": ["BPPV", "Inner ear problems", "Meniere's disease", "Head injury", "Migraine"],
        "treatments": ["Canalith repositioning maneuvers", "Vestibular rehabilitation", "Medications", "Balance exercises"],
        "prevention": ["Avoid sudden head movements", "Sleep with head elevated"],
        "when_to_see_doctor": "See a doctor for persistent vertigo."
    },
    "restless_leg_syndrome": {
        "name": "Restless Leg Syndrome",
        "type": "Neurological Sleep Disorder",
        "symptoms": ["Uncomfortable sensations in legs", "Urge to move legs", "Symptoms worse at rest", "Sleep disturbances"],
        "causes": ["Often unknown", "Iron deficiency", "Kidney failure", "Diabetes", "Pregnancy"],
        "treatments": ["Treat underlying conditions", "Iron supplements", "Medications", "Regular exercise", "Leg massages"],
        "prevention": ["Avoid caffeine, alcohol, tobacco", "Regular sleep schedule"],
        "when_to_see_doctor": "See a doctor if symptoms interfere with sleep."
    },
    "fibromyalgia": {
        "name": "Fibromyalgia",
        "type": "Chronic Pain Disorder",
        "symptoms": ["Widespread pain", "Fatigue", "Sleep disturbances", "Cognitive difficulties", "Headaches", "Depression"],
        "causes": ["Exact cause unknown", "Genetics", "Infections", "Trauma", "Abnormal pain processing"],
        "treatments": ["Medications", "Pain relievers", "Physical therapy", "Counseling", "Exercise", "CBT"],
        "prevention": ["No known prevention", "Manage stress", "Regular exercise"],
        "when_to_see_doctor": "See a doctor for persistent widespread pain and fatigue."
    },
    "tendonitis": {
        "name": "Tendonitis",
        "type": "Musculoskeletal Inflammation",
        "symptoms": ["Pain at tendon", "Tenderness", "Mild swelling", "Pain worsens with movement", "Stiffness"],
        "causes": ["Repetitive motion", "Sudden injury", "Aging", "Poor posture", "Sports activities"],
        "treatments": ["Rest", "Ice", "Pain relievers", "Physical therapy", "Stretching", "Corticosteroid injections"],
        "prevention": ["Warm up before exercise", "Use proper technique", "Strengthen muscles"],
        "when_to_see_doctor": "See a doctor if pain persists despite rest."
    },
    "bursitis": {
        "name": "Bursitis",
        "type": "Joint Inflammation",
        "symptoms": ["Joint pain", "Swelling", "Warmth around joint", "Limited range of motion"],
        "causes": ["Repetitive motions", "Sudden injury", "Prolonged pressure", "Inflammatory arthritis"],
        "treatments": ["Rest", "Ice", "Pain relievers", "Physical therapy", "Corticosteroid injections"],
        "prevention": ["Use proper techniques", "Strengthen muscles", "Take breaks"],
        "when_to_see_doctor": "See a doctor for severe pain, swelling, or fever."
    },
    "bipolar_disorder": {
        "name": "Bipolar Disorder",
        "type": "Mental Health Disorder",
        "symptoms": ["Manic episodes: elevated mood", "Racing thoughts", "Impulsive behavior", "Depressive episodes", "Mood swings"],
        "causes": ["Genetics", "Brain chemistry", "Environmental factors", "Stress"],
        "treatments": ["Mood stabilizers", "Antipsychotic medications", "Psychotherapy", "Family therapy", "Support groups"],
        "prevention": ["No known prevention", "Early treatment", "Medication adherence"],
        "when_to_see_doctor": "See a mental health professional for mood swings or risky behavior."
    },
    "ptsd": {
        "name": "Post-Traumatic Stress Disorder",
        "type": "Mental Health Disorder",
        "symptoms": ["Intrusive memories", "Nightmares", "Emotional distress", "Avoiding trauma reminders", "Hypervigilance"],
        "causes": ["Experiencing traumatic event", "Combat", "Assault", "Serious accident", "Natural disaster"],
        "treatments": ["Psychotherapy (CBT, EMDR)", "Medications", "Exposure therapy", "Group therapy"],
        "prevention": ["Seek support after trauma", "Early intervention", "Build resilience"],
        "when_to_see_doctor": "See a mental health professional if symptoms persist for more than a month."
    },
    "chronic_kidney_disease": {
        "name": "Chronic Kidney Disease",
        "type": "Kidney Disorder",
        "symptoms": ["Often no early symptoms", "Fatigue", "Swelling in feet", "Shortness of breath", "Nausea", "High blood pressure"],
        "causes": ["Diabetes", "High blood pressure", "Glomerulonephritis", "Polycystic kidney disease"],
        "treatments": ["Treat underlying cause", "Blood pressure medications", "Low-protein diet", "Dialysis", "Kidney transplant"],
        "prevention": ["Control diabetes and blood pressure", "Maintain healthy weight", "Don't smoke"],
        "when_to_see_doctor": "See a doctor for persistent swelling or fatigue."
    },
    "bladder_cancer": {
        "name": "Bladder Cancer",
        "type": "Malignant Neoplasm",
        "symptoms": ["Blood in urine", "Painful urination", "Frequent urination", "Urgent need to urinate", "Pelvic pain"],
        "causes": ["Smoking", "Exposure to chemicals", "Chronic bladder inflammation", "Age", "Gender (more common in men)"],
        "treatments": ["Surgery", "Intravesical therapy", "Chemotherapy", "Radiation therapy", "Immunotherapy"],
        "prevention": ["Don't smoke", "Avoid chemical exposure", "Drink plenty of water"],
        "when_to_see_doctor": "See a doctor immediately for blood in urine."
    },
    "vitiligo": {
        "name": "Vitiligo",
        "type": "Skin Condition",
        "symptoms": ["Loss of skin color in patches", "Premature whitening of hair", "Loss of color in mouth tissues"],
        "causes": ["Autoimmune disorder", "Genetics", "Trigger event (stress, sunburn)", "Not contagious"],
        "treatments": ["Topical corticosteroids", "Phototherapy", "Skin grafting", "Tattooing", "Sunscreen"],
        "prevention": ["No known prevention", "Protect skin from sun"],
        "when_to_see_doctor": "See a dermatologist for patches of skin color loss."
    },
    "hemophilia": {
        "name": "Hemophilia",
        "type": "Blood Clotting Disorder",
        "symptoms": ["Excessive bleeding from cuts", "Large bruises", "Joint pain and swelling", "Blood in urine or stool", "Nosebleeds"],
        "causes": ["Genetic disorder (X-linked)", "Deficiency of clotting factors", "Inherited from parents"],
        "treatments": ["Replacement therapy (clotting factor concentrates)", "Preventive treatment", "Physical therapy"],
        "prevention": ["Genetic counseling", "Prenatal testing", "Prevent injuries"],
        "when_to_see_doctor": "Seek immediate care for head injury or severe bleeding."
    }
}

# Read current database file
with open('disease_database.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find where DISEASE_DATABASE dictionary ends (the closing brace before functions)
# We need to insert before the last '}' of the DISEASE_DATABASE dict
import re

# Find the pattern "}\n\n\ndef get_disease_info" which marks the end of DISEASE_DATABASE
pattern = r'(\}\n\n\ndef get_disease_info)'
match = re.search(pattern, content)

if not match:
    print("Error: Could not find insertion point")
    exit(1)

insertion_point = match.start()

# Build the new diseases string
new_diseases_str = ""
for key, value in new_diseases_dict.items():
    new_diseases_str += f',\n    "{key}": {{\n'
    new_diseases_str += f'        "name": "{value["name"]}",\n'
    new_diseases_str += f'        "type": "{value["type"]}",\n'
    new_diseases_str += f'        "symptoms": {value["symptoms"]},\n'
    new_diseases_str += f'        "causes": {value["causes"]},\n'
    new_diseases_str += f'        "treatments": {value["treatments"]},\n'
    new_diseases_str += f'        "prevention": {value["prevention"]},\n'
    new_diseases_str += f'        "when_to_see_doctor": "{value["when_to_see_doctor"]}"\n'
    new_diseases_str += '    }'

# Insert the new diseases
new_content = content[:insertion_point] + new_diseases_str + '\n' + content[insertion_point:]

# Write back
with open('disease_database.py', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Successfully added 30 new diseases!")

# Verify
from disease_database import DISEASE_DATABASE
print(f"Total diseases now: {len(DISEASE_DATABASE)}")
print("New diseases added:", list(new_diseases_dict.keys())[:5], "... and 25 more")
