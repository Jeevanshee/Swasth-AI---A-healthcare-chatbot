
new_diseases = {
    "hepatitis_b": {
        "name": "Hepatitis B",
        "type": "Viral Liver Infection",
        "symptoms": ["Yellowing of skin/eyes (jaundice)", "Dark urine", "Extreme fatigue", "Nausea", "Abdominal pain"],
        "causes": ["Hepatitis B virus (HBV)", "Sexual contact", "Sharing needles", "Mother to child at birth"],
        "prevention": ["Hepatitis B vaccine", "Safe sex practices", "Avoid sharing needles"],
        "when_to_see_doctor": "See a doctor if you have symptoms of hepatitis or think you've been exposed."
    },
    "hepatitis_c": {
        "name": "Hepatitis C",
        "type": "Viral Liver Infection",
        "symptoms": ["Bleeding easily", "Bruising easily", "Fatigue", "Poor appetite", "Jaundice"],
        "causes": ["Hepatitis C virus (HCV)", "Contact with infected blood", "Sharing needles"],
        "prevention": ["Avoid sharing needles", "Safe tattooing/piercing", "Safe sex"],
        "when_to_see_doctor": "Seek care if you have symptoms or risk factors for Hepatitis C."
    },
    "hiv_aids": {
        "name": "HIV/AIDS",
        "type": "Viral Immune System Disease",
        "symptoms": ["Fever", "Chills", "Rash", "Night sweats", "Muscle aches", "Sore throat", "Fatigue"],
        "causes": ["Human Immunodeficiency Virus (HIV)", "Unprotected sex", "Sharing needles", "Blood transfusion"],
        "prevention": ["PrEP medication", "Condom use", "Regular testing", "Limit sexual partners"],
        "when_to_see_doctor": "See a doctor immediately if you think you've been exposed to HIV."
    },
    "chronic_kidney_disease": {
        "name": "Chronic Kidney Disease",
        "type": "Kidney Disorder",
        "symptoms": ["Nausea", "Vomiting", "Loss of appetite", "Fatigue", "Sleep problems", "Changes in urination"],
        "causes": ["Diabetes", "High blood pressure", "Heart disease", "Obesity", "Family history"],
        "prevention": ["Manage diabetes and blood pressure", "Healthy diet", "Limit salt", "Don't smoke"],
        "when_to_see_doctor": "See a doctor if you have signs of kidney problems or risk factors."
    },
    "addisons_disease": {
        "name": "Addison's Disease",
        "type": "Endocrine Disorder",
        "symptoms": ["Extreme fatigue", "Weight loss", "Darkening of skin", "Low blood pressure", "Salt craving"],
        "causes": ["Damage to adrenal glands", "Autoimmune response"],
        "prevention": ["None known (autoimmune)", "Manage with medication"],
        "when_to_see_doctor": "See a doctor for persistent fatigue, weight loss, or skin changes."
    },
    "cushings_syndrome": {
        "name": "Cushing's Syndrome",
        "type": "Endocrine Disorder",
        "symptoms": ["Weight gain (midsection, face)", "Pink/purple stretch marks", "Fatigue", "Muscle weakness"],
        "causes": ["Excess cortisol", "Long-term corticosteroid use", "Pituitary tumor"],
        "prevention": ["Monitor corticosteroid use"],
        "when_to_see_doctor": "See a doctor for unexplained weight gain or other symptoms."
    },
    "hashimotos_thyroiditis": {
        "name": "Hashimoto's Thyroiditis",
        "type": "Autoimmune Thyroid Disorder",
        "symptoms": ["Fatigue", "Cold sensitivity", "Constipation", "Pale dry skin", "Puffy face"],
        "causes": ["Autoimmune attack on thyroid", "Genetics"],
        "prevention": ["None known (autoimmune)"],
        "when_to_see_doctor": "See a doctor for persistent tiredness or other hypothyroidism symptoms."
    },
    "sjogrens_syndrome": {
        "name": "Sjogren's Syndrome",
        "type": "Autoimmune Disorder",
        "symptoms": ["Dry eyes", "Dry mouth", "Joint pain", "Swelling", "Stiffness"],
        "causes": ["Autoimmune response", "Genetics"],
        "prevention": ["None known"],
        "when_to_see_doctor": "See a doctor for persistent dry eyes or dry mouth."
    },
    "bells_palsy": {
        "name": "Bell's Palsy",
        "type": "Neurological Disorder",
        "symptoms": ["Sudden weakness in facial muscles", "Drooping eyelid or mouth", "Drooling", "Pain around jaw"],
        "causes": ["Inflammation of facial nerve", "Viral infections"],
        "prevention": ["Manage underlying conditions"],
        "when_to_see_doctor": "Seek immediate care for any facial paralysis (to rule out stroke)."
    },
    "guillain_barre_syndrome": {
        "name": "Guillain-Barre Syndrome",
        "type": "Neurological Disorder",
        "symptoms": ["Pins and needles in fingers/toes", "Weakness in legs spreading to upper body", "Unsteady walking"],
        "causes": ["Autoimmune response often after infection (respiratory/digestive)"],
        "prevention": ["None known"],
        "when_to_see_doctor": "Seek emergency care for tingling/weakness, especially if spreading."
    },
    "myasthenia_gravis": {
        "name": "Myasthenia Gravis",
        "type": "Neurological Disorder",
        "symptoms": ["Muscle weakness worsened by activity", "Drooping eyelids", "Double vision", "Difficulty swallowing"],
        "causes": ["Autoimmune antibodies blocking nerve signals"],
        "prevention": ["None known", "Avoid triggers like stress/fatigue"],
        "when_to_see_doctor": "See a doctor for muscle weakness associated with difficulty breathing or swallowing."
    },
    "pulmonary_embolism": {
        "name": "Pulmonary Embolism",
        "type": "Cardiovascular Emergency",
        "symptoms": ["Sudden shortness of breath", "Chest pain", "Cough (maybe blood)", "Rapid heartbeat"],
        "causes": ["Blood clot in leg (DVT) traveling to lungs"],
        "prevention": ["Prevent DVT (move legs during travel)", "Blood thinners if prescribed"],
        "when_to_see_doctor": "CALL EMERGENCY SERVICES immediately for sudden shortness of breath."
    },
    "cystic_fibrosis": {
        "name": "Cystic Fibrosis",
        "type": "Genetic Disorder",
        "symptoms": ["Persistent cough with mucus", "Wheezing", "Frequent lung infections", "Poor growth"],
        "causes": ["Defective gene (CFTR)"],
        "prevention": ["Genetic counseling"],
        "when_to_see_doctor": "Regular follow-ups required; seek care for worsening respiratory symptoms."
    },
    "sarcoidosis": {
        "name": "Sarcoidosis",
        "type": "Inflammatory Disease",
        "symptoms": ["Fatigue", "Swollen lymph nodes", "Weight loss", "Persistent dry cough", "Shortness of breath"],
        "causes": ["Unknown (immune reaction)"],
        "prevention": ["None known"],
        "when_to_see_doctor": "See a doctor if you have persistent cough or shortness of breath."
    },
    "hemophilia": {
        "name": "Hemophilia",
        "type": "Blood Disorder",
        "symptoms": ["Unexplained and excessive bleeding", "Large or deep bruises", "Pain/swelling in joints"],
        "causes": ["Genetic mutation (X-linked)"],
        "prevention": ["Genetic counseling", "Avoiding injury"],
        "when_to_see_doctor": "Seek care for heavy bleeding or signs of internal bleeding."
    },
    "thalassemia": {
        "name": "Thalassemia",
        "type": "Blood Disorder",
        "symptoms": ["Fatigue", "Weakness", "Pale skin", "Facial bone deformities", "Slow growth"],
        "causes": ["Genetic DNA mutation affecting hemoglobin"],
        "prevention": ["Genetic counseling"],
        "when_to_see_doctor": "See a doctor for fatigue or suspected anemia."
    },
    "uterine_fibroids": {
        "name": "Uterine Fibroids",
        "type": "Reproductive Condition",
        "symptoms": ["Heavy menstrual bleeding", "Pelvic pressure/pain", "Frequent urination"],
        "causes": ["Hormonal changes", "Genetics"],
        "prevention": ["Healthy lifestyle"],
        "when_to_see_doctor": "See a doctor for persistent pelvic pain or heavy periods."
    },
    "cervical_cancer": {
        "name": "Cervical Cancer",
        "type": "Cancer",
        "symptoms": ["Vaginal bleeding after intercourse/between periods", "Watery bloody discharge", "Pelvic pain"],
        "causes": ["HPV infection"],
        "prevention": ["HPV vaccine", "Routine Pap smear screenings", "Safe sex"],
        "when_to_see_doctor": "See a doctor for irregular bleeding or pelvic pain."
    },
    "breast_cancer": {
        "name": "Breast Cancer",
        "type": "Cancer",
        "symptoms": ["Lump in breast", "Change in breast size/shape", "Skin dimpling", "Nipple inversion"],
        "causes": ["Genetics (BRCA)", "Age", "Hormonal factors"],
        "prevention": ["Regular screenings (mammograms)", "Self-exams", "Healthy weight"],
        "when_to_see_doctor": "See a doctor immediately if you find a lump or breast changes."
    },
    "stomach_cancer": {
        "name": "Stomach Cancer",
        "type": "Cancer",
        "symptoms": ["Fatigue", "Bloating after eating", "Severe heartburn", "Nausea", "Stomach pain"],
        "causes": ["GERD", "Smoking", "Diet high in salty/smoked foods", "H. pylori infection"],
        "prevention": ["Treat H. pylori", "Eat fruits/veggies", "Stop smoking"],
        "when_to_see_doctor": "See a doctor for persistent digestive issues."
    },
    "pancreatic_cancer": {
        "name": "Pancreatic Cancer",
        "type": "Cancer",
        "symptoms": ["Abdominal pain radiating to back", "Loss of appetite", "Jaundice", "Light colored stools"],
        "causes": ["Smoking", "Diabetes", "Chronic pancreatitis", "Family history"],
        "prevention": ["Stop smoking", "Maintain healthy weight", "Healthy diet"],
        "when_to_see_doctor": "See a doctor for unexplained weight loss, jaundice, or persistent pain."
    },
    "liver_cancer": {
        "name": "Liver Cancer",
        "type": "Cancer",
        "symptoms": ["Weight loss", "Upper abdominal pain", "Nausea/vomiting", "General weakness", "Jaundice"],
        "causes": ["Chronic Hepatitis B or C", "Cirrhosis", "Heavy alcohol use"],
        "prevention": ["Vaccinate for Hep B", "Treat Hep C", "Limit alcohol"],
        "when_to_see_doctor": "See a doctor for abdominal swelling or jaundice."
    },
    "diabetic_retinopathy": {
        "name": "Diabetic Retinopathy",
        "type": "Eye Disease",
        "symptoms": ["Spots or dark strings floating in vision", "Blurred vision", "Fluctuating vision", "Vision loss"],
        "causes": ["Can happen to anyone with diabetes (Type 1 or 2)"],
        "prevention": ["Control blood sugar", "Control blood pressure", "Annual eye exams"],
        "when_to_see_doctor": "See an eye doctor immediately for vision changes."
    },
    "labyrinthitis": {
        "name": "Labyrinthitis",
        "type": "Inner Ear Disorder",
        "symptoms": ["Dizziness", "Vertigo", "Loss of balance", "Nausea", "Tinnitus"],
        "causes": ["Viral infection (cold or flu)", "Bacterial infection"],
        "prevention": ["Hygiene to prevent infections"],
        "when_to_see_doctor": "See a doctor for severe dizziness or vertigo."
    },
    "laryngitis": {
        "name": "Laryngitis",
        "type": "Throat Condition",
        "symptoms": ["Hoarseness", "Weak voice", "Tickling sensation in throat", "Dry throat"],
        "causes": ["Viral infection", "Voice strain", "Reflux"],
        "prevention": ["Avoid yelling", "Drink water", "Treat GERD"],
        "when_to_see_doctor": "See a doctor if symptoms last > 2 weeks."
    },
    "gingivitis": {
        "name": "Gingivitis",
        "type": "Gum Disease",
        "symptoms": ["Swollen puffy gums", "Dark red gums", "Gums causing bleeding when brushing", "Bad breath"],
        "causes": ["Poor oral hygiene", "Plaque buildup"],
        "prevention": ["Brush twice daily", "Floss daily", "Regular dental checkups"],
        "when_to_see_doctor": "See a dentist if gums bleed regularly."
    },
    "hemorrhoids": {
        "name": "Hemorrhoids",
        "type": "Rectal Condition",
        "symptoms": ["Itching or irritation in anal region", "Pain or discomfort", "Swelling around anus", "Bleeding during bowel movements"],
        "causes": ["Straining during bowel movements", "Sitting for long periods", "Chronic diarrhea/constipation"],
        "prevention": ["Eat high-fiber foods", "Drink plenty of fluids", "Don't strain"],
        "when_to_see_doctor": "See a doctor for bleeding or severe pain."
    },
    "urinary_incontinence": {
        "name": "Urinary Incontinence",
        "type": "Urological Condition",
        "symptoms": ["Leaking urine when coughing/sneezing", "Sudden strong urge to urinate"],
        "causes": ["Weak bladder muscles", "Nerve damage", "Age", "Pregnancy"],
        "prevention": ["Pelvic floor exercises (Kegels)", "Maintain healthy weight"],
        "when_to_see_doctor": "See a doctor if incontinence interferes with daily life."
    },
    "chickenpox": {
        "name": "Chickenpox",
        "type": "Viral Infection",
        "symptoms": ["Itchy blister-like rash", "Fever", "Tiredness", "Loss of appetite"],
        "causes": ["Varicella-zoster virus"],
        "prevention": ["Chickenpox vaccine"],
        "when_to_see_doctor": "See a doctor if rash spreads to eyes, or is very red/warm (infected)."
    },
    "cellulitis": {
        "name": "Cellulitis",
        "type": "Bacterial Skin Infection",
        "symptoms": ["Red area of skin that tends to expand", "Swelling", "Tenderness", "Pain", "Warmth", "Fever"],
        "causes": ["Bacteria (Strep/Staph) entering through crack in skin"],
        "prevention": ["Clean wounds immediately", "Moisturize skin"],
        "when_to_see_doctor": "Seek immediate care for rapidly changing red skin, fever, or red streaks."
    }
}

import json

file_path = 'disease_database.py'

def format_disease(key, data):
    # Manual formatting to match existing style roughly
    s = f'    "{key}": {{\n'
    s += f'        "name": "{data["name"]}",\n'
    s += f'        "type": "{data["type"]}",\n'
    
    # Symptoms list
    s += '        "symptoms": [\n'
    for i, sym in enumerate(data["symptoms"]):
        comma = "," if i < len(data["symptoms"]) - 1 else ""
        s += f'            "{sym}"{comma}\n'
    s += '        ],\n'
    
    # Causes list
    s += '        "causes": [\n'
    for i, cause in enumerate(data["causes"]):
        comma = "," if i < len(data["causes"]) - 1 else ""
        s += f'            "{cause}"{comma}\n'
    s += '        ],\n'
    
    # Prevention list
    s += '        "prevention": [\n'
    for i, prev in enumerate(data["prevention"]):
        comma = "," if i < len(data["prevention"]) - 1 else ""
        s += f'            "{prev}"{comma}\n'
    s += '        ],\n'
    
    s += f'        "when_to_see_doctor": "{data["when_to_see_doctor"]}"\n'
    s += '    },\n'
    return s

try:
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    # Find the closing brace of DISEASE_DATABASE
    # It should be the line that acts as the closing brace for the huge dict.
    # We look for the last "}" that has 0 indentation (or close to 0) before class SymptomMatcher
    
    insert_idx = -1
    for i, line in enumerate(lines):
        if line.strip() == "}" and lines[i+1].strip() == "": 
             # Heuristic: The dict usually ends with } and then a newline before classes
             # But let's verify context carefully
             # In previous step we saw line 4559 is }
             pass
    
    # Based on previous view_file, line 4559 is "}"
    # Let's verify line 4559 content
    if lines[4558].strip() == "}":
        insert_idx = 4558
    else:
        # scan for specific line range mentioned in view_file (shifted by deletions)
        # We know it ends around line 4559.
        # Let's search for "erectile_dysfunction" and map from there.
        for i, line in enumerate(lines):
            if '"erectile_dysfunction":' in line:
                # Find the closing } of this disease dict
                # Then find the closing } of the main dict
                j = i
                while "}," not in lines[j] and j < len(lines):
                    j += 1
                # lines[j] is "    }," or similar
                # The next non-empty line should be "}"
                k = j + 1
                while k < len(lines) and lines[k].strip() == "":
                    k += 1
                if lines[k].strip() == "}":
                    insert_idx = k
                    break
    
    if insert_idx != -1:
        print(f"Insertion point found at line {insert_idx+1}")
        
        # Prepare content to insert
        new_content_block = ""
        for key, data in new_diseases.items():
            new_content_block += format_disease(key, data)
            
        # Insert
        lines.insert(insert_idx, new_content_block)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.writelines(lines)
        print("Successfully added 30 new diseases.")
        
    else:
        print("Could not find insertion point!")

except Exception as e:
    print(f"Error: {e}")
