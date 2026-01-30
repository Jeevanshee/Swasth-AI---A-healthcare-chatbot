
final_diseases = {
    "marfan_syndrome": {
        "name": "Marfan Syndrome",
        "type": "Genetic Disorder",
        "symptoms": ["Tall and thin build", "Disproportionately long arms/legs", "Heart murmurs", "Nearsightedness"],
        "causes": ["Mutation in FBN1 gene"],
        "prevention": ["Genetic counseling"],
        "when_to_see_doctor": "See a doctor for skeletal abnormalities or heart concerns."
    },
    "ehlers_danlos_syndrome": {
        "name": "Ehlers-Danlos Syndrome",
        "type": "Genetic Disorder",
        "symptoms": ["Overly flexible joints", "Stretchy skin", "Fragile skin", "Joint pain"],
        "causes": ["Genetic mutations affecting collagen"],
        "prevention": ["Genetic counseling"],
        "when_to_see_doctor": "See a doctor for frequent dislocations or unusual skin elasticity."
    },
    "turner_syndrome": {
        "name": "Turner Syndrome",
        "type": "Genetic Disorder",
        "symptoms": ["Short stature", "Delayed puberty", "Heart defects", "Learning disabilities"],
        "causes": ["Missing or incomplete X chromosome (females)"],
        "prevention": ["None known (chromosomal)"],
        "when_to_see_doctor": "See a doctor for growth delays or delayed puberty."
    },
    "klinefelter_syndrome": {
        "name": "Klinefelter Syndrome",
        "type": "Genetic Disorder",
        "symptoms": ["Infertility", "Small testicles", "Breast growth (males)", "Tall stature"],
        "causes": ["Extra X chromosome (XXY) in males"],
        "prevention": ["None known (chromosomal)"],
        "when_to_see_doctor": "See a doctor for infertility or developmental concerns."
    },
    "phenylketonuria": {
        "name": "Phenylketonuria (PKU)",
        "type": "Metabolic Disorder",
        "symptoms": ["Musty odor associated with breath/skin", "Seizures", "Skin rashes", "Delayed development"],
        "causes": ["Genetic defect in breaking down phenylalanine"],
        "prevention": ["Newborn screening", "Special diet"],
        "when_to_see_doctor": "See a doctor immediately if newborn screening is positive."
    },
    "tay_sachs_disease": {
        "name": "Tay-Sachs Disease",
        "type": "Genetic Disorder",
        "symptoms": ["Loss of motor skills", "Seizures", "Vision loss", "Cherry-red spot in eye"],
        "causes": ["Genetic enzyme deficiency"],
        "prevention": ["Carrier screening"],
        "when_to_see_doctor": "See a doctor for developmental regression in infants."
    },
    "niemann_pick_disease": {
        "name": "Niemann-Pick Disease",
        "type": "Metabolic Disorder",
        "symptoms": ["Enlarged liver/spleen", "Difficulty moving eyes vertically", "Unsteady gait"],
        "causes": ["Genetic mutations"],
        "prevention": ["Carrier screening"],
        "when_to_see_doctor": "See a doctor for enlarged abdomen or neurological signs."
    },
    "gaucher_disease": {
        "name": "Gaucher Disease",
        "type": "Metabolic Disorder",
        "symptoms": ["Enlarged spleen/liver", "Bone pain", "Fatigue", "easy bruising"],
        "causes": ["Genetic enzyme deficiency"],
        "prevention": ["Carrier screening"],
        "when_to_see_doctor": "See a doctor for bone pain or unexplained abdominal swelling."
    },
    "fabry_disease": {
        "name": "Fabry Disease",
        "type": "Metabolic Disorder",
        "symptoms": ["Pain in hands/feet", "Dark red spots on skin", "Decreased sweating"],
        "causes": ["Genetic enzyme deficiency (X-linked)"],
        "prevention": ["Genetic counseling"],
        "when_to_see_doctor": "See a doctor for unexplained pain crises in extremities."
    },
    "pompe_disease": {
        "name": "Pompe Disease",
        "type": "Metabolic Disorder",
        "symptoms": ["Muscle weakness", "Floppy infant", "Breathing difficulties", "Enlarged heart"],
        "causes": ["Genetic enzyme deficiency"],
        "prevention": ["Genetic counseling"],
        "when_to_see_doctor": "See a doctor for muscle weakness or breathing issues in infants."
    },
    "hirsutism": {
        "name": "Hirsutism",
        "type": "Endocrine Condition",
        "symptoms": ["Excessive hair growth (women) on face/chest/back", "Acne", "Deepening voice"],
        "causes": ["PCOS", "Cushing's syndrome", "Excess androgens", "Tumors"],
        "prevention": ["Manage underlying conditions", "Weight loss can help"],
        "when_to_see_doctor": "See a doctor for sudden or rapid hair growth."
    },
    "hyperhidrosis": {
        "name": "Hyperhidrosis",
        "type": "Dermatological Condition",
        "symptoms": ["Excessive sweating (hands/feet/underarms)", "Sweating not related to heat/exercise"],
        "causes": ["Overactive sweat glands", "Anxiety", "Thyroid issues"],
        "prevention": ["Antiperspirants", "Wear breathable clothing"],
        "when_to_see_doctor": "See a doctor if sweating disrupts daily routine."
    },
    "alopecia_areata": {
        "name": "Alopecia Areata",
        "type": "Autoimmune Skin Disease",
        "symptoms": ["Patchy hair loss", "Coin-sized bald spots", "Itching or burning before hair loss"],
        "causes": ["Autoimmune attack on hair follicles"],
        "prevention": ["None known", "Reduce stress"],
        "when_to_see_doctor": "See a doctor for sudden patchy hair loss."
    },
    "keratosis_pilaris": {
        "name": "Keratosis Pilaris",
        "type": "Skin Condition",
        "symptoms": ["Small bumps on upper arms/thighs", "Rough 'sandpaper' skin", "Painless"],
        "causes": ["Buildup of keratin"],
        "prevention": ["Moisturize", "Gentle exfoliation"],
        "when_to_see_doctor": "Usually harmless; see a doctor if concerned about appearance."
    },
    "melasma": {
        "name": "Melasma",
        "type": "Skin Condition",
        "symptoms": ["Brown/gray-brown patches on face", "Patches on cheeks, bridge of nose, forehead"],
        "causes": ["Sun exposure", "Hormonal changes (pregnancy)", "Genetics"],
        "prevention": ["Sunscreen daily", "Avoid sun exposure"],
        "when_to_see_doctor": "See a dermatologist for persistent skin discoloration."
    },
    "contact_dermatitis": {
        "name": "Contact Dermatitis",
        "type": "Skin Reaction",
        "symptoms": ["Red rash", "Itching", "Dry/cracked skin", "Bumps or blisters"],
        "causes": ["Allergic reaction (poison ivy, nickel)", "Irritant (soap, chemicals)"],
        "prevention": ["Identify and avoid irritants", "Wear gloves"],
        "when_to_see_doctor": "See a doctor if rash is severe, painful, or doesn't clear up."
    },
    "seborrheic_dermatitis": {
        "name": "Seborrheic Dermatitis",
        "type": "Skin Condition",
        "symptoms": ["Scaly patches", "Red skin", "Stubborn dandruff", "Oily areas"],
        "causes": ["Yeast (Malassezia)", "Stress", "Genetics"],
        "prevention": ["Daily cleansing", "Medicated shampoos"],
        "when_to_see_doctor": "See a doctor if it's uncomfortable or causes anxiety."
    },
    "dyshidrotic_eczema": {
        "name": "Dyshidrotic Eczema",
        "type": "Skin Condition",
        "symptoms": ["Small blisters on hands/feet", "Intense itching", "Pain", "Dry/peeling skin"],
        "causes": ["Stress", "Allergies", "Moist hands"],
        "prevention": ["Moisturize", "Avoid triggers"],
        "when_to_see_doctor": "See a doctor for painful or infected blisters."
    },
    "nummular_eczema": {
        "name": "Nummular Eczema",
        "type": "Skin Condition",
        "symptoms": ["Coin-shaped spots on skin", "Itchy/burn", "Oozing or crusting"],
        "causes": ["Dry skin", "Insect bites", "Injury"],
        "prevention": ["Moisturize", "Avoid hot showers"],
        "when_to_see_doctor": "See a doctor if spots don't heal or look infected."
    },
    "pityriasis_rosea": {
        "name": "Pityriasis Rosea",
        "type": "Skin Condition",
        "symptoms": ["Large 'herald patch'", "Smaller spots spreading in pine-tree pattern", "Itching"],
        "causes": ["Viral infection (likely HHV)"],
        "prevention": ["None known"],
        "when_to_see_doctor": "See a doctor to confirm diagnosis and rule out other rashes."
    }
}

file_path = 'disease_database.py'

def format_disease(key, data):
    s = f'    "{key}": {{\n'
    s += f'        "name": "{data["name"]}",\n'
    s += f'        "type": "{data["type"]}",\n'
    s += '        "symptoms": [\n'
    for i, sym in enumerate(data["symptoms"]):
        comma = "," if i < len(data["symptoms"]) - 1 else ""
        s += f'            "{sym}"{comma}\n'
    s += '        ],\n'
    s += '        "causes": [\n'
    for i, cause in enumerate(data["causes"]):
        comma = "," if i < len(data["causes"]) - 1 else ""
        s += f'            "{cause}"{comma}\n'
    s += '        ],\n'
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
    
    # Logic to find insertion:
    # Look for "class SymptomMatcher"
    # Then look backwards for the closing brace '}' of the dict.
    
    insert_idx = -1
    for i, line in enumerate(lines):
        if "class SymptomMatcher" in line:
            # Look backwards from here
            for j in range(i-1, -1, -1):
                if lines[j].strip() == "}":
                    insert_idx = j
                    break
            break
            
    if insert_idx != -1:
        print(f"Insertion point found at line {insert_idx+1}")
        
        # Prepare content
        new_content_block = ""
        for key, data in final_diseases.items():
            new_content_block += format_disease(key, data)
            
        # Check previous line for comma
        prev_line_idx = insert_idx - 1
        while lines[prev_line_idx].strip() == "":
            prev_line_idx -= 1
            
        print(f"Line before insertion: {lines[prev_line_idx]}")

        # Insert
        lines.insert(insert_idx, new_content_block)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.writelines(lines)
        print("Successfully added 20 FINAL diseases.")
        
    else:
        print("Could not find insertion point!")

except Exception as e:
    print(f"Error: {e}")
