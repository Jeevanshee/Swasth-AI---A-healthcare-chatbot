# Script to add 30 new diseases to disease_database.py
# This will append the new diseases to the existing file

new_diseases = """
    # INFECTIOUS DISEASES (Additional 5)
    "shingles": {
        "name": "Shingles (Herpes Zoster)",
        "type": "Viral Infectious Disease",
        "symptoms": [
            "Painful rash with fluid-filled blisters",
            "Burning, tingling, or numbness",
            "Pain on one side of body",
            "Sensitivity to touch",
            "Fever and chills",
            "Headache",
            "Fatigue"
        ],
        "causes": [
            "Reactivation of varicella-zoster virus",
            "Weakened immune system",
            "Age over 50",
            "Stress",
            "Certain medications"
        ],
        "treatments": [
            "Antiviral medications (acyclovir, valacyclovir)",
            "Pain relievers",
            "Topical creams",
            "Cool compresses",
            "Keep rash clean"
        ],
        "prevention": [
            "Shingles vaccine (Shingrix) for adults 50+",
            "Maintain healthy immune system",
            "Manage stress"
        ],
        "when_to_see_doctor": "See a doctor immediately if you suspect shingles, especially if near eyes. Early treatment reduces complications."
    },
    
    "hepatitis_c": {
        "name": "Hepatitis C",
        "type": "Viral Liver Infection",
        "symptoms": [
            "Often no symptoms initially",
            "Fatigue",
            "Fever",
            "Nausea and vomiting",
            "Loss of appetite",
            "Abdominal pain",
            "Dark urine",
            "Jaundice"
        ],
        "causes": [
            "Hepatitis C virus (HCV)",
            "Blood-to-blood contact",
            "Sharing needles",
            "Unsafe medical procedures",
            "Blood transfusions before 1992"
        ],
        "treatments": [
            "Direct-acting antiviral medications",
            "Treatment typically 8-12 weeks",
            "Cure rate over 95%",
            "Avoid alcohol",
            "Regular monitoring"
        ],
        "prevention": [
            "Don't share needles",
            "Ensure sterile equipment for tattoos",
            "Practice safe sex",
            "Get tested if at risk"
        ],
        "when_to_see_doctor": "Get tested if you've ever injected drugs or received blood transfusion before 1992."
    },
    
    "mumps": {
        "name": "Mumps",
        "type": "Viral Infectious Disease",
        "symptoms": [
            "Swollen, painful salivary glands",
            "Fever",
            "Headache",
            "Muscle aches",
            "Fatigue",
            "Loss of appetite",
            "Pain while chewing"
        ],
        "causes": [
            "Mumps virus",
            "Respiratory droplets",
            "Saliva contact",
            "Lack of vaccination"
        ],
        "treatments": [
            "No specific antiviral treatment",
            "Rest and isolation",
            "Plenty of fluids",
            "Soft foods",
            "Pain relievers"
        ],
        "prevention": [
            "MMR vaccine (2 doses)",
            "Avoid close contact with infected persons",
            "Good hand hygiene"
        ],
        "when_to_see_doctor": "See a doctor if you suspect mumps. Seek immediate care for severe headache or testicular pain."
    },
    
    "rubella": {
        "name": "Rubella (German Measles)",
        "type": "Viral Infectious Disease",
        "symptoms": [
            "Mild fever",
            "Rash (starts on face)",
            "Swollen lymph nodes",
            "Headache",
            "Runny nose",
            "Red eyes",
            "Joint pain"
        ],
        "causes": [
            "Rubella virus",
            "Airborne transmission",
            "Direct contact",
            "Lack of vaccination"
        ],
        "treatments": [
            "No specific treatment",
            "Rest and isolation",
            "Fever reducers",
            "Plenty of fluids",
            "Avoid pregnant women"
        ],
        "prevention": [
            "MMR vaccine",
            "Avoid contact with infected persons",
            "Pregnant women should ensure immunity"
        ],
        "when_to_see_doctor": "See a doctor if you suspect rubella, especially if pregnant."
    },
    
    "tetanus": {
        "name": "Tetanus (Lockjaw)",
        "type": "Bacterial Infectious Disease",
        "symptoms": [
            "Jaw cramping (lockjaw)",
            "Muscle stiffness",
            "Painful muscle spasms",
            "Difficulty swallowing",
            "Seizures",
            "Fever"
        ],
        "causes": [
            "Clostridium tetani bacteria",
            "Bacteria enters through wounds",
            "Puncture wounds, cuts, burns",
            "Contaminated objects",
            "Lack of vaccination"
        ],
        "treatments": [
            "Tetanus immune globulin",
            "Antibiotics",
            "Wound care",
            "Muscle relaxants",
            "Hospitalization"
        ],
        "prevention": [
            "Tetanus vaccination (DTaP, Tdap)",
            "Booster every 10 years",
            "Clean wounds thoroughly",
            "Seek medical care for deep wounds"
        ],
        "when_to_see_doctor": "Seek emergency care immediately for any symptoms of tetanus or deep/dirty wounds."
    },
    
    # CARDIOVASCULAR (Additional 3)
    "arrhythmia": {
        "name": "Cardiac Arrhythmia",
        "type": "Heart Rhythm Disorder",
        "symptoms": [
            "Irregular heartbeat",
            "Rapid or slow heartbeat",
            "Fluttering in chest",
            "Dizziness",
            "Shortness of breath",
            "Chest pain",
            "Fatigue",
            "Fainting"
        ],
        "causes": [
            "Coronary artery disease",
            "High blood pressure",
            "Heart attack",
            "Electrolyte imbalances",
            "Thyroid problems",
            "Excessive caffeine or alcohol"
        ],
        "treatments": [
            "Medications (beta-blockers, antiarrhythmics)",
            "Blood thinners",
            "Cardioversion",
            "Catheter ablation",
            "Pacemaker",
            "Lifestyle modifications"
        ],
        "prevention": [
            "Heart-healthy lifestyle",
            "Limit caffeine and alcohol",
            "Don't smoke",
            "Manage stress",
            "Control blood pressure"
        ],
        "when_to_see_doctor": "Seek emergency care for chest pain, severe shortness of breath, or fainting."
    },
    
    "cardiomyopathy": {
        "name": "Cardiomyopathy",
        "type": "Heart Muscle Disease",
        "symptoms": [
            "Shortness of breath",
            "Fatigue",
            "Swelling in legs and ankles",
            "Bloating",
            "Dizziness",
            "Chest pain",
            "Heart palpitations"
        ],
        "causes": [
            "Genetic factors",
            "Long-term high blood pressure",
            "Heart valve problems",
            "Heart attack damage",
            "Excessive alcohol use"
        ],
        "treatments": [
            "Medications (ACE inhibitors, beta-blockers)",
            "Implanted devices (pacemaker, ICD)",
            "Surgery",
            "Lifestyle changes",
            "Cardiac rehabilitation"
        ],
        "prevention": [
            "Healthy lifestyle",
            "Control blood pressure",
            "Maintain healthy weight",
            "Avoid excessive alcohol"
        ],
        "when_to_see_doctor": "See a doctor for shortness of breath or unexplained fatigue."
    },
    
    "pericarditis": {
        "name": "Pericarditis",
        "type": "Heart Inflammation",
        "symptoms": [
            "Sharp chest pain",
            "Pain improves when sitting up",
            "Shortness of breath",
            "Heart palpitations",
            "Low-grade fever",
            "Weakness"
        ],
        "causes": [
            "Viral infection",
            "Bacterial infection",
            "Heart attack",
            "Heart surgery",
            "Autoimmune disorders",
            "Trauma to chest"
        ],
        "treatments": [
            "NSAIDs (ibuprofen, aspirin)",
            "Colchicine",
            "Corticosteroids",
            "Rest",
            "Treat underlying cause"
        ],
        "prevention": [
            "Prompt treatment of infections",
            "Follow treatment for autoimmune conditions"
        ],
        "when_to_see_doctor": "Seek immediate care for chest pain, especially if severe or with fever."
    },
    
    # RESPIRATORY (Additional 3)
    "pleurisy": {
        "name": "Pleurisy (Pleuritis)",
        "type": "Respiratory Inflammation",
        "symptoms": [
            "Sharp chest pain (worse with breathing)",
            "Shortness of breath",
            "Cough",
            "Fever",
            "Rapid, shallow breathing"
        ],
        "causes": [
            "Viral infection",
            "Bacterial pneumonia",
            "Pulmonary embolism",
            "Autoimmune disorders",
            "Chest injury"
        ],
        "treatments": [
            "Treat underlying cause",
            "Pain relievers",
            "Antibiotics if bacterial",
            "Rest",
            "Breathing exercises"
        ],
        "prevention": [
            "Prevent respiratory infections",
            "Get vaccinated",
            "Don't smoke"
        ],
        "when_to_see_doctor": "See a doctor for chest pain, especially with fever or difficulty breathing."
    },
    
    "pneumothorax": {
        "name": "Pneumothorax (Collapsed Lung)",
        "type": "Respiratory Emergency",
        "symptoms": [
            "Sudden chest pain",
            "Shortness of breath",
            "Rapid breathing",
            "Rapid heart rate",
            "Fatigue",
            "Bluish skin color (severe)"
        ],
        "causes": [
            "Chest injury or trauma",
            "Lung disease (COPD)",
            "Ruptured air blisters",
            "Mechanical ventilation",
            "Smoking"
        ],
        "treatments": [
            "Observation for small cases",
            "Needle aspiration",
            "Chest tube insertion",
            "Surgery for recurrent cases",
            "Oxygen therapy"
        ],
        "prevention": [
            "Don't smoke",
            "Avoid high altitudes if at risk",
            "Avoid scuba diving if history"
        ],
        "when_to_see_doctor": "Seek emergency care immediately for sudden chest pain and shortness of breath."
    },
    
    "pulmonary_fibrosis": {
        "name": "Pulmonary Fibrosis",
        "type": "Chronic Lung Disease",
        "symptoms": [
            "Shortness of breath",
            "Dry cough",
            "Fatigue",
            "Unexplained weight loss",
            "Aching muscles and joints",
            "Clubbing of fingertips"
        ],
        "causes": [
            "Often unknown (idiopathic)",
            "Exposure to toxins (asbestos, silica)",
            "Radiation therapy",
            "Certain medications",
            "Autoimmune diseases"
        ],
        "treatments": [
            "Medications to slow progression",
            "Oxygen therapy",
            "Pulmonary rehabilitation",
            "Lung transplant for severe cases"
        ],
        "prevention": [
            "Avoid exposure to lung toxins",
            "Don't smoke",
            "Use protective equipment at work"
        ],
        "when_to_see_doctor": "See a doctor for persistent shortness of breath or chronic cough."
    },
    
    # GASTROINTESTINAL (Additional 4)
    "appendicitis": {
        "name": "Appendicitis",
        "type": "Surgical Emergency",
        "symptoms": [
            "Sudden pain near navel, shifting to lower right abdomen",
            "Pain worsens with movement",
            "Nausea and vomiting",
            "Loss of appetite",
            "Low-grade fever",
            "Abdominal swelling"
        ],
        "causes": [
            "Blockage of appendix opening",
            "Infection",
            "Inflammatory bowel disease",
            "Abdominal trauma"
        ],
        "treatments": [
            "Emergency appendectomy (surgery)",
            "Antibiotics",
            "IV fluids",
            "Pain management"
        ],
        "prevention": [
            "High-fiber diet may reduce risk",
            "Prompt treatment prevents rupture"
        ],
        "when_to_see_doctor": "Seek emergency care immediately for severe abdominal pain in lower right abdomen."
    },
    
    "hemorrhoids": {
        "name": "Hemorrhoids (Piles)",
        "type": "Vascular Condition",
        "symptoms": [
            "Painless bleeding during bowel movements",
            "Itching or irritation in anal area",
            "Pain or discomfort",
            "Swelling around anus",
            "Lump near anus"
        ],
        "causes": [
            "Straining during bowel movements",
            "Chronic constipation or diarrhea",
            "Sitting for long periods",
            "Pregnancy",
            "Obesity",
            "Low-fiber diet"
        ],
        "treatments": [
            "High-fiber diet",
            "Stool softeners",
            "Sitz baths",
            "Over-the-counter creams",
            "Rubber band ligation",
            "Surgery for severe cases"
        ],
        "prevention": [
            "Eat high-fiber foods",
            "Drink plenty of water",
            "Don't strain during bowel movements",
            "Exercise regularly"
        ],
        "when_to_see_doctor": "See a doctor for persistent bleeding or severe pain."
    },
    
    "peptic_ulcer": {
        "name": "Peptic Ulcer Disease",
        "type": "Digestive Disorder",
        "symptoms": [
            "Burning stomach pain",
            "Feeling of fullness or bloating",
            "Heartburn",
            "Nausea",
            "Pain often between meals",
            "Dark or bloody stools (if bleeding)"
        ],
        "causes": [
            "H. pylori bacterial infection",
            "Long-term use of NSAIDs",
            "Excess stomach acid",
            "Smoking",
            "Excessive alcohol"
        ],
        "treatments": [
            "Antibiotics for H. pylori",
            "Proton pump inhibitors",
            "H2 blockers",
            "Antacids",
            "Stop NSAIDs if possible"
        ],
        "prevention": [
            "Avoid NSAIDs or take with food",
            "Limit alcohol",
            "Don't smoke",
            "Manage stress"
        ],
        "when_to_see_doctor": "See a doctor for persistent stomach pain. Seek emergency care for bloody stools."
    },
    
    "cirrhosis": {
        "name": "Liver Cirrhosis",
        "type": "Chronic Liver Disease",
        "symptoms": [
            "Fatigue",
            "Easy bruising and bleeding",
            "Itchy skin",
            "Jaundice",
            "Fluid accumulation in abdomen",
            "Swelling in legs",
            "Weight loss"
        ],
        "causes": [
            "Chronic alcohol abuse",
            "Hepatitis B or C",
            "Fatty liver disease",
            "Autoimmune hepatitis",
            "Bile duct diseases"
        ],
        "treatments": [
            "Treat underlying cause",
            "Stop alcohol completely",
            "Medications for complications",
            "Low-sodium diet",
            "Liver transplant for end-stage"
        ],
        "prevention": [
            "Drink alcohol in moderation or not at all",
            "Maintain healthy weight",
            "Get vaccinated for hepatitis B"
        ],
        "when_to_see_doctor": "See a doctor for persistent fatigue or jaundice."
    },
    
    # ENDOCRINE (Additional 2)
    "addisons_disease": {
        "name": "Addison's Disease",
        "type": "Endocrine Disorder",
        "symptoms": [
            "Extreme fatigue",
            "Weight loss",
            "Darkening of skin",
            "Low blood pressure",
            "Salt craving",
            "Nausea and vomiting",
            "Muscle pain"
        ],
        "causes": [
            "Autoimmune destruction of adrenal glands",
            "Tuberculosis",
            "Cancer spread to adrenal glands",
            "Genetic factors"
        ],
        "treatments": [
            "Hormone replacement therapy",
            "Lifelong medication",
            "Increase dose during stress",
            "Wear medical alert bracelet"
        ],
        "prevention": [
            "No known prevention",
            "Prompt treatment of infections"
        ],
        "when_to_see_doctor": "See a doctor for persistent fatigue or skin darkening."
    },
    
    "cushings_syndrome": {
        "name": "Cushing's Syndrome",
        "type": "Endocrine Disorder",
        "symptoms": [
            "Weight gain (especially upper body)",
            "Rounded face",
            "Fatty hump between shoulders",
            "Purple stretch marks",
            "Thinning skin",
            "Fatigue",
            "High blood pressure"
        ],
        "causes": [
            "Long-term corticosteroid use",
            "Pituitary tumor",
            "Adrenal tumor",
            "Genetic factors"
        ],
        "treatments": [
            "Reduce corticosteroid use if possible",
            "Surgery to remove tumor",
            "Radiation therapy",
            "Medications to control cortisol"
        ],
        "prevention": [
            "Use corticosteroids only as prescribed",
            "Use lowest effective dose"
        ],
        "when_to_see_doctor": "See a doctor for unexplained weight gain or easy bruising."
    },
    
    # NEUROLOGICAL (Additional 4)
    "peripheral_neuropathy": {
        "name": "Peripheral Neuropathy",
        "type": "Nerve Disorder",
        "symptoms": [
            "Numbness or tingling in hands or feet",
            "Sharp, burning pain",
            "Extreme sensitivity to touch",
            "Lack of coordination",
            "Muscle weakness"
        ],
        "causes": [
            "Diabetes",
            "Alcoholism",
            "Vitamin deficiencies",
            "Infections",
            "Autoimmune diseases",
            "Certain medications"
        ],
        "treatments": [
            "Treat underlying condition",
            "Pain medications",
            "Antidepressants for nerve pain",
            "Physical therapy",
            "Topical treatments"
        ],
        "prevention": [
            "Manage diabetes",
            "Avoid excessive alcohol",
            "Eat balanced diet",
            "Exercise regularly"
        ],
        "when_to_see_doctor": "See a doctor for persistent tingling or pain in hands or feet."
    },
    
    "bells_palsy": {
        "name": "Bell's Palsy",
        "type": "Neurological Disorder",
        "symptoms": [
            "Sudden weakness on one side of face",
            "Drooping of face",
            "Difficulty closing eye",
            "Drooling",
            "Pain around jaw",
            "Loss of taste"
        ],
        "causes": [
            "Exact cause unknown",
            "Viral infection",
            "Inflammation of facial nerve",
            "Diabetes"
        ],
        "treatments": [
            "Corticosteroids",
            "Antiviral medications",
            "Eye care (drops, patch)",
            "Physical therapy",
            "Most recover within 3-6 months"
        ],
        "prevention": [
            "No known prevention",
            "Manage diabetes"
        ],
        "when_to_see_doctor": "See a doctor immediately for sudden facial weakness. Rule out stroke."
    },
    
    "vertigo": {
        "name": "Vertigo (BPPV)",
        "type": "Balance Disorder",
        "symptoms": [
            "Sensation of spinning",
            "Dizziness",
            "Balance problems",
            "Nausea and vomiting",
            "Headache",
            "Triggered by head movements"
        ],
        "causes": [
            "Benign paroxysmal positional vertigo (BPPV)",
            "Inner ear problems",
            "Meniere's disease",
            "Head injury",
            "Migraine"
        ],
        "treatments": [
            "Canalith repositioning maneuvers",
            "Vestibular rehabilitation",
            "Medications (meclizine)",
            "Balance exercises"
        ],
        "prevention": [
            "Avoid sudden head movements",
            "Sleep with head elevated",
            "Adequate hydration"
        ],
        "when_to_see_doctor": "See a doctor for persistent vertigo."
    },
    
    "restless_leg_syndrome": {
        "name": "Restless Leg Syndrome (RLS)",
        "type": "Neurological Sleep Disorder",
        "symptoms": [
            "Uncomfortable sensations in legs",
            "Urge to move legs",
            "Symptoms worse at rest or evening",
            "Relief with movement",
            "Sleep disturbances"
        ],
        "causes": [
            "Often unknown",
            "Iron deficiency",
            "Kidney failure",
            "Diabetes",
            "Pregnancy",
            "Genetics"
        ],
        "treatments": [
            "Treat underlying conditions",
            "Iron supplements if deficient",
            "Dopaminergic medications",
            "Regular exercise",
            "Leg massages"
        ],
        "prevention": [
            "Avoid caffeine, alcohol, tobacco",
            "Regular sleep schedule",
            "Maintain adequate iron levels"
        ],
        "when_to_see_doctor": "See a doctor if symptoms interfere with sleep."
    },
    
    # MUSCULOSKELETAL (Additional 3)
    "fibromyalgia": {
        "name": "Fibromyalgia",
        "type": "Chronic Pain Disorder",
        "symptoms": [
            "Widespread musculoskeletal pain",
            "Fatigue",
            "Sleep disturbances",
            "Cognitive difficulties",
            "Headaches",
            "Depression and anxiety"
        ],
        "causes": [
            "Exact cause unknown",
            "Genetics",
            "Infections or illness",
            "Physical or emotional trauma",
            "Abnormal pain processing"
        ],
        "treatments": [
            "Medications (duloxetine, pregabalin)",
            "Pain relievers",
            "Physical therapy",
            "Counseling",
            "Regular exercise",
            "Cognitive behavioral therapy"
        ],
        "prevention": [
            "No known prevention",
            "Manage stress",
            "Regular exercise",
            "Adequate sleep"
        ],
        "when_to_see_doctor": "See a doctor for persistent widespread pain and fatigue."
    },
    
    "tendonitis": {
        "name": "Tendonitis",
        "type": "Musculoskeletal Inflammation",
        "symptoms": [
            "Pain at tendon",
            "Tenderness",
            "Mild swelling",
            "Pain worsens with movement",
            "Stiffness"
        ],
        "causes": [
            "Repetitive motion or overuse",
            "Sudden injury",
            "Aging",
            "Poor posture",
            "Sports activities"
        ],
        "treatments": [
            "Rest",
            "Ice application",
            "Pain relievers",
            "Physical therapy",
            "Stretching exercises",
            "Corticosteroid injections"
        ],
        "prevention": [
            "Warm up before exercise",
            "Use proper technique",
            "Strengthen muscles",
            "Take breaks during repetitive activities"
        ],
        "when_to_see_doctor": "See a doctor if pain persists despite rest."
    },
    
    "bursitis": {
        "name": "Bursitis",
        "type": "Joint Inflammation",
        "symptoms": [
            "Joint pain and tenderness",
            "Swelling",
            "Warmth around joint",
            "Limited range of motion",
            "Pain worsens with movement"
        ],
        "causes": [
            "Repetitive motions",
            "Sudden injury",
            "Prolonged pressure on joint",
            "Inflammatory arthritis",
            "Gout"
        ],
        "treatments": [
            "Rest affected joint",
            "Ice application",
            "Pain relievers",
            "Physical therapy",
            "Corticosteroid injections"
        ],
        "prevention": [
            "Use proper techniques",
            "Strengthen muscles around joints",
            "Take breaks",
            "Use cushioning pads"
        ],
        "when_to_see_doctor": "See a doctor for severe pain, swelling, or fever."
    },
    
    # MENTAL HEALTH (Additional 2)
    "bipolar_disorder": {
        "name": "Bipolar Disorder",
        "type": "Mental Health Disorder",
        "symptoms": [
            "Manic episodes: elevated mood, increased energy",
            "Racing thoughts",
            "Impulsive behavior",
            "Depressive episodes: sadness, hopelessness",
            "Loss of interest in activities",
            "Mood swings"
        ],
        "causes": [
            "Genetics",
            "Brain structure and chemistry",
            "Environmental factors",
            "Stress"
        ],
        "treatments": [
            "Mood stabilizers (lithium)",
            "Antipsychotic medications",
            "Psychotherapy",
            "Family therapy",
            "Support groups"
        ],
        "prevention": [
            "No known prevention",
            "Early treatment",
            "Medication adherence",
            "Stress management"
        ],
        "when_to_see_doctor": "See a mental health professional for mood swings or risky behavior."
    },
    
    "ptsd": {
        "name": "Post-Traumatic Stress Disorder (PTSD)",
        "type": "Mental Health Disorder",
        "symptoms": [
            "Intrusive memories or flashbacks",
            "Nightmares",
            "Severe emotional distress",
            "Avoiding reminders of trauma",
            "Negative thoughts",
            "Irritability",
            "Hypervigilance"
        ],
        "causes": [
            "Experiencing traumatic event",
            "Combat exposure",
            "Physical or sexual assault",
            "Serious accident",
            "Natural disaster"
        ],
        "treatments": [
            "Psychotherapy (trauma-focused CBT, EMDR)",
            "Medications (antidepressants)",
            "Exposure therapy",
            "Group therapy",
            "Stress management"
        ],
        "prevention": [
            "Seek support after trauma",
            "Early intervention",
            "Build resilience",
            "Strong social support"
        ],
        "when_to_see_doctor": "See a mental health professional if symptoms persist for more than a month."
    },
    
    # KIDNEY/URINARY (Additional 2)
    "chronic_kidney_disease": {
        "name": "Chronic Kidney Disease (CKD)",
        "type": "Kidney Disorder",
        "symptoms": [
            "Often no symptoms in early stages",
            "Fatigue",
            "Swelling in feet and ankles",
            "Shortness of breath",
            "Nausea",
            "Loss of appetite",
            "High blood pressure"
        ],
        "causes": [
            "Diabetes",
            "High blood pressure",
            "Glomerulonephritis",
            "Polycystic kidney disease",
            "Recurrent kidney infections"
        ],
        "treatments": [
            "Treat underlying cause",
            "Blood pressure medications",
            "Low-protein, low-sodium diet",
            "Dialysis for advanced disease",
            "Kidney transplant"
        ],
        "prevention": [
            "Control diabetes and blood pressure",
            "Maintain healthy weight",
            "Don't smoke",
            "Exercise regularly"
        ],
        "when_to_see_doctor": "See a doctor for persistent swelling or fatigue."
    },
    
    "bladder_cancer": {
        "name": "Bladder Cancer",
        "type": "Malignant Neoplasm",
        "symptoms": [
            "Blood in urine",
            "Painful urination",
            "Frequent urination",
            "Urgent need to urinate",
            "Pelvic pain",
            "Back pain"
        ],
        "causes": [
            "Smoking",
            "Exposure to chemicals",
            "Chronic bladder inflammation",
            "Age",
            "Gender (more common in men)"
        ],
        "treatments": [
            "Surgery",
            "Intravesical therapy",
            "Chemotherapy",
            "Radiation therapy",
            "Immunotherapy"
        ],
        "prevention": [
            "Don't smoke",
            "Avoid chemical exposure",
            "Drink plenty of water"
        ],
        "when_to_see_doctor": "See a doctor immediately for blood in urine."
    },
    
    # SKIN (Additional 1)
    "vitiligo": {
        "name": "Vitiligo",
        "type": "Skin Condition",
        "symptoms": [
            "Loss of skin color in patches",
            "Premature whitening of hair",
            "Loss of color in mouth tissues",
            "Patches often on sun-exposed areas"
        ],
        "causes": [
            "Autoimmune disorder",
            "Genetics",
            "Trigger event (stress, sunburn)",
            "Not contagious"
        ],
        "treatments": [
            "Topical corticosteroids",
            "Phototherapy",
            "Skin grafting",
            "Tattooing",
            "Sunscreen (very important)"
        ],
        "prevention": [
            "No known prevention",
            "Protect skin from sun",
            "Manage stress"
        ],
        "when_to_see_doctor": "See a dermatologist for patches of skin color loss."
    },
    
    # BLOOD (Additional 1)
    "hemophilia": {
        "name": "Hemophilia",
        "type": "Blood Clotting Disorder",
        "symptoms": [
            "Excessive bleeding from cuts",
            "Large bruises",
            "Joint pain and swelling",
            "Blood in urine or stool",
            "Nosebleeds without cause"
        ],
        "causes": [
            "Genetic disorder (X-linked)",
            "Deficiency of clotting factors",
            "Inherited from parents"
        ],
        "treatments": [
            "Replacement therapy (clotting factor concentrates)",
            "Preventive treatment",
            "Physical therapy",
            "Avoid certain medications"
        ],
        "prevention": [
            "Genetic counseling",
            "Prenatal testing available",
            "Prevent injuries"
        ],
        "when_to_see_doctor": "Seek immediate care for head injury or severe bleeding."
    },
"""

# Read the current file
with open('disease_database.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the position to insert (before the closing brace)
insert_pos = content.rfind('}')
if insert_pos == -1:
    print("Error: Could not find closing brace")
    exit(1)

# Insert the new diseases
new_content = content[:insert_pos] + ',\n' + new_diseases + '\n}'

# Write back
with open('disease_database.py', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Successfully added 30 new diseases!")

# Verify
from disease_database import DISEASE_DATABASE
print(f"Total diseases now: {len(DISEASE_DATABASE)}")
