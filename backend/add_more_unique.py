import json
from disease_database import DISEASE_DATABASE

# Candidate list of potentially new diseases
CANDIDATES = {
    "progeria": {
        "name": "Progeria",
        "type": "Genetic Disorder",
        "symptoms": ["Rapid aging", "Hair loss", "Aged-looking skin", "Joint abnormalities", "Loss of body fat"],
        "causes": ["Mutation in LMNA gene"],
        "prevention": ["Cannot be prevented"],
        "when_to_see_doctor": "Diagnosed in infancy; regular monitoring required."
    },
    "tay_sachs": {
        "name": "Tay-Sachs Disease",
        "type": "Genetic Disorder",
        "symptoms": ["Loss of motor skills", "Exaggerated startle response", "Seizures", "Vision loss", "Cherry-red spot in eye"],
        "causes": ["HEXA gene mutation (enzyme deficiency)"],
        "prevention": ["Genetic screening"],
        "when_to_see_doctor": "See a doctor if infant development slows or regresses."
    },
    "gaucher_disease": {
         "name": "Gaucher Disease",
         "type": "Genetic Metabolic Disorder",
         "symptoms": ["Enlarged spleen/liver", "Bone pain", "Anemia", "Fatigue", "Bruising"],
         "causes": ["GBA gene mutation (enzyme deficiency)"],
         "prevention": ["Genetic counseling"],
         "when_to_see_doctor": "See a doctor for unexplained abdominal swelling or bone pain."
    },
    "achondroplasia": {
        "name": "Achondroplasia",
        "type": "Bone Growth Disorder (Dwarfism)",
        "symptoms": ["Short stature", "Short arms/legs", "Large head", "Prominent forehead", "Flattened bridge of nose"],
        "causes": ["FGFR3 gene mutation"],
        "prevention": ["Cannot be prevented"],
        "when_to_see_doctor": "Regular pediatric monitoring for growth and spine health."
    },
    "fragile_x": {
        "name": "Fragile X Syndrome",
        "type": "Genetic Disorder",
        "symptoms": ["Developmental delays", "Learning disabilities", "Social anxiety", "Long face", "Large ears"],
        "causes": ["Mutation in FMR1 gene"],
        "prevention": ["Genetic counseling"],
        "when_to_see_doctor": "See a doctor for developmental delays or behavioral issues."
    },
    "prader_willi": {
        "name": "Prader-Willi Syndrome",
        "type": "Genetic Disorder",
        "symptoms": ["Chronic hunger (hyperphagia)", "Obesity", "Intellectual disability", "Short stature", "Small hands/feet"],
        "causes": ["Loss of function in specific genes on chromosome 15"],
        "prevention": ["Cannot be prevented"],
        "when_to_see_doctor": "See a doctor for newborn feeding issues or uncontrollable childhood hunger."
    },
    "angelman_syndrome": {
        "name": "Angelman Syndrome",
        "type": "Genetic Disorder",
        "symptoms": ["Delayed development", "Intellectual disability", "Speech problems", "Ataxia", "Happy/excitable demeanor"],
        "causes": ["loss of function of UBE3A gene on chromosome 15"],
        "prevention": ["Cannot be prevented"],
        "when_to_see_doctor": "See a doctor for delayed motor skills or speech."
    },
    "williams_syndrome": {
        "name": "Williams Syndrome",
        "type": "Genetic Disorder",
        "symptoms": ["Cardiovascular problems", "Distinctive facial features", "Learning disabilities", "Highly social personality"],
        "causes": ["Deletion of genes on chromosome 7"],
        "prevention": ["Cannot be prevented"],
        "when_to_see_doctor": "See a doctor for heart murmurs or developmental concerns."
    },
    "cri_du_chat": {
         "name": "Cri du Chat Syndrome",
         "type": "Chromosomal Condition",
         "symptoms": ["High-pitched cat-like cry", "Intellectual disability", "Small head size", "Low birth weight"],
         "causes": ["Deletion on chromosome 5"],
         "prevention": ["Cannot be prevented"],
         "when_to_see_doctor": "Diagnosed at birth; ongoing supportive care needed."
    },
    "edwards_syndrome": {
        "name": "Edwards Syndrome (Trisomy 18)",
        "type": "Chromosomal Condition",
        "symptoms": ["Low birth weight", "Small abnormally shaped head", "Heart defects", "Organ abnormalities"],
        "causes": ["Extra chromosome 18"],
        "prevention": ["Prenatal screening"],
        "when_to_see_doctor": "Immediate neonatal intensive care usually required."
    },
    "patau_syndrome": {
        "name": "Patau Syndrome (Trisomy 13)",
        "type": "Chromosomal Condition",
        "symptoms": ["Cleft lip/palate", "Extra fingers/toes", "Heart defects", "Brain abnormalities"],
        "causes": ["Extra chromosome 13"],
        "prevention": ["Prenatal screening"],
        "when_to_see_doctor": "Immediate neonatal care required."
    },
    "albinism": {
        "name": "Albinism",
        "type": "Genetic Condition",
        "symptoms": ["Very pale skin/hair/eyes", "Vision problems", "Sensitivity to sun"],
        "causes": ["Defect in melanin production (multiple genes)"],
        "prevention": ["Genetic counseling"],
        "when_to_see_doctor": "See an eye doctor regularly; strict sun protection."
    },
    "pku": {
        "name": "Phenylketonuria (PKU)",
        "type": "Metabolic Disorder",
        "symptoms": ["Musty odor only breath/skin", "Seizures", "Skin rashes", "Hyperactivity"],
        "causes": ["PAH gene mutation (cannot break down phenylalanine)"],
        "prevention": ["Newborn screening", "Strict low-protein diet"],
        "when_to_see_doctor": "Immediate dietary management after newborn screening."
    },
    "maple_syrup_urine": {
        "name": "Maple Syrup Urine Disease",
        "type": "Metabolic Disorder",
        "symptoms": ["Sweet-smelling urine", "Poor feeding", "Vomiting", "Lethargy"],
        "causes": ["Deficiency in enzyme complex for BCAAs"],
        "prevention": ["Newborn screening", "Special diet"],
        "when_to_see_doctor": "Emergency care for newborn with sweet urine smell or lethargy."
    },
    "galactosemia": {
        "name": "Galactosemia",
        "type": "Metabolic Disorder",
        "symptoms": ["Jaundice", "Vomiting", "Enlarged liver", "Cataracts"],
        "causes": ["Inability to process galactose (milk sugar)"],
        "prevention": ["Avoid milk/galactose", "Soy formula"],
        "when_to_see_doctor": "See a doctor if newborn reacts poorly to milk."
    },
    "wilson_disease": {
         "name": "Wilson's Disease",
         "type": "Genetic Disorder",
         "symptoms": ["Fatigue", "Yellowing skin (jaundice)", "Kayser-Fleischer rings (eyes)", "Tremors"],
         "causes": ["Copper accumulation in liver/brain"],
         "prevention": ["Genetic testing", "Low copper diet"],
         "when_to_see_doctor": "See a doctor for unexplained tremors or jaundice."
    },
    "alpha1_antitrypsin": {
        "name": "Alpha-1 Antitrypsin Deficiency",
        "type": "Genetic Disorder",
        "symptoms": ["Shortness of breath", "Wheezing", "Liver disease", "Repeated lung infections"],
        "causes": ["SERPINA1 gene mutation"],
        "prevention": ["Don't smoke", "Avoid lung irritants"],
        "when_to_see_doctor": "See a doctor for early onset emphysema symptoms."
    },
    "myasthenia_gravis": {
        "name": "Myasthenia Gravis",
        "type": "Autoimmune Neuromuscular Disease",
        "symptoms": ["Muscle weakness", "Droopy eyelids", "Double vision", "Difficulty swallowing", "Shortness of breath"],
        "causes": ["Antibodies blocking acetylcholine receptors"],
        "prevention": ["Avoid triggers (stress, illness)", "Rest"],
        "when_to_see_doctor": "See a doctor for droopy eyelids or muscle weakness."
    },
    "als": {
        "name": "Amyotrophic Lateral Sclerosis (ALS)",
        "type": "Neurodegenerative Disease",
        "symptoms": ["Muscle weakness", "Tripping/falling", "Slurred speech", "Muscle cramps/twitching"],
        "causes": ["Motor neuron death (Unknown/Genetic)"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "See a neurologist for progressive muscle weakness."
    },
    "guillain_barre": {
        "name": "Guillain-Barre Syndrome",
        "type": "Autoimmune Disorder",
        "symptoms": ["Tingling in feet/hands", "Weakness spreading upwards", "Unsteady walking", "Difficulty breathing"],
        "causes": ["Post-infection immune response (Campylobacter, flu, Zika)"],
        "prevention": ["Wait before vaccination if history exists"],
        "when_to_see_doctor": "Seek EMERGENCY care for spreading weakness or breathing trouble."
    },
    "bells_palsy": {
        "name": "Bell's Palsy",
        "type": "Neurological Condition",
        "symptoms": ["Sudden weakness on one side of face", "Drooping mouth/eyelid", "Drooling", "Loss of taste"],
        "causes": ["Inflammation of facial nerve (viral)"],
        "prevention": ["Manage viral risks"],
        "when_to_see_doctor": "See a doctor immediately (rule out stroke)."
    },
    "trigeminal_neuralgia": {
        "name": "Trigeminal Neuralgia",
        "type": "Chronic Pain Condition",
        "symptoms": ["Sudden severe facial pain", "Shock-like pain (jaw/cheek)", "Pain triggered by touching face/chewing"],
        "causes": ["Blood vessel compressing trigeminal nerve"],
        "prevention": ["Avoid triggers (cold wind, specific foods)"],
        "when_to_see_doctor": "See a doctor for severe, recurrent facial pain."
    },
    "cluster_headache": {
        "name": "Cluster Headaches",
        "type": "Headache Disorder",
        "symptoms": ["Excruciating pain around one eye", "Red/tearing eye", "Runny nose", "Restlessness"],
        "causes": ["Abnormalities in hypothalamus"],
        "prevention": ["Avoid alcohol/tobacco during cluster periods"],
        "when_to_see_doctor": "See a doctor for new or severe headache patterns."
    },
    "crps": {
        "name": "Complex Regional Pain Syndrome",
        "type": "Chronic Pain Condition",
        "symptoms": ["Continuous burning pain", "Changes in skin temperature/color", "Swelling", "Sensitivity to touch"],
        "causes": ["Dysfunction of nervous system after injury"],
        "prevention": ["Early mobilization after stroke/injury"],
        "when_to_see_doctor": "See a doctor for persistent, disproportionate pain after injury."
    },
    "ankylosing_spondylitis": {
        "name": "Ankylosing Spondylitis",
        "type": "Arthritis",
        "symptoms": ["Back pain/stiffness (worse in morning)", "Fused vertebrae (bamboo spine)", "Stooped posture"],
        "causes": ["Genetic (HLA-B27)", "Inflammation"],
        "prevention": ["Exercise", "Don't smoke"],
        "when_to_see_doctor": "See a doctor for chronic back pain starting before age 45."
    },
    "pagets_disease": {
         "name": "Paget's Disease of Bone",
         "type": "Bone Disease",
         "symptoms": ["Bone pain", "Misshapen bones", "Fractures", "Hearing loss (skull involvement)"],
         "causes": ["Disrupted bone recycling process"],
         "prevention": ["Ensure adequate calcium/vitamin D"],
         "when_to_see_doctor": "See a doctor for bone pain or deformity."
    },
    "rickets": {
        "name": "Rickets",
        "type": "Bone Disease (Children)",
        "symptoms": ["Delayed growth", "Bow legs", "Weakness", "Bone pain"],
        "causes": ["Vitamin D or Calcium deficiency"],
        "prevention": ["Vitamin D supplements", "Sun exposure", "Calcium-rich diet"],
        "when_to_see_doctor": "See a doctor for bone deformities in children."
    },
    "scurvy": {
        "name": "Scurvy",
        "type": "Nutritional Deficiency",
        "symptoms": ["Bleeding gums", "Bruising", "Fatigue", "Joint pain", "Poor wound healing"],
        "causes": ["Severe Vitamin C deficiency"],
        "prevention": ["Eat citrus fruits/vegetables"],
        "when_to_see_doctor": "See a doctor for unexplained bleeding or bruising."
    },
    "beriberi": {
        "name": "Beriberi",
        "type": "Nutritional Deficiency",
        "symptoms": ["Numbness/tingling", "Muscle weakness", "Mental confusion", "Heart failure (wet beriberi)"],
        "causes": ["Thiamine (Vitamin B1) deficiency"],
        "prevention": ["Thiamine-rich foods (whole grains, meat)"],
        "when_to_see_doctor": "See a doctor for weakness or heart symptoms."
    },
    "pellagra": {
        "name": "Pellagra",
        "type": "Nutritional Deficiency",
        "symptoms": ["Dermatitis (sun-sensitive rash)", "Diarrhea", "Dementia", "Sores in mouth"],
        "causes": ["Niacin (Vitamin B3) deficiency"],
        "prevention": ["Eat niacin-rich foods (poultry, peanuts, tuna)"],
        "when_to_see_doctor": "See a doctor for persistent rash and digestive issues."
    },
    "botulism": {
        "name": "Botulism",
        "type": "Bacterial Toxin Illness",
        "symptoms": ["Double vision", "Drooping eyelids", "Slurred speech", "Difficulty swallowing", "Muscle weakness"],
        "causes": ["Clostridium botulinum toxin (improperly canned food)"],
        "prevention": ["Proper canning techniques", "Don't give honey to infants"],
        "when_to_see_doctor": "Seek EMERGENCY care for signs of paralysis."
    },
    "anthrax": {
        "name": "Anthrax",
        "type": "Bacterial Infection",
        "symptoms": ["Skin ulcer with black center", "Fever", "Shortness of breath (inhalation)", "Nausea"],
        "causes": ["Bacillus anthracis spores"],
        "prevention": ["Vaccine (high risk)", "Avoid infected animals"],
        "when_to_see_doctor": "Seek emergency care after exposure to spores or strange skin ulcers."
    },
    "plague": {
        "name": "Plague",
        "type": "Bacterial Infection",
        "symptoms": ["Swollen lymph nodes (buboes)", "Fever", "Chills", "Weakness"],
        "causes": ["Yersinia pestis via fleas"],
        "prevention": ["Rodent control", "Flea repellent"],
        "when_to_see_doctor": "Seek emergency care for sudden fever and swollen nodes."
    },
    "leprosy": {
        "name": "Leprosy (Hansen's Disease)",
        "type": "Bacterial Infection",
        "symptoms": ["Discolored skin patches", "Numbness", "Muscle weakness", "Eye problems"],
        "causes": ["Mycobacterium leprae"],
        "prevention": ["Treat cases early to stop spread"],
        "when_to_see_doctor": "See a doctor for numb skin patches."
    },
    "marburg": {
        "name": "Marburg Virus",
        "type": "Viral Hemorrhagic Fever",
        "symptoms": ["High fever", "Severe headache", "Muscle pain", "Diarrhea", "Vomiting", "Bleeding"],
        "causes": ["Marburg virus (fruit bats)"],
        "prevention": ["Avoid fruit bat caves", "Infection control"],
        "when_to_see_doctor": "Seek IMMEDIATE isolation for hemorrhagic fever symptoms."
    },
    "nipah": {
        "name": "Nipah Virus",
        "type": "Viral Infection",
        "symptoms": ["Fever", "Headache", "Cough", "Confusion", "Seizures", "Coma"],
        "causes": ["Nipah virus (bats/pigs)"],
        "prevention": ["Avoid raw date palm sap", "Avoid sick pigs"],
        "when_to_see_doctor": "Seek emergency care for encephalitis symptoms."
    },
    "mers": {
        "name": "MERS (Middle East Respiratory Syndrome)",
        "type": "Viral Infection",
        "symptoms": ["Fever", "Cough", "Shortness of breath"],
        "causes": ["MERS-CoV (camels)"],
        "prevention": ["Hygiene around camels"],
        "when_to_see_doctor": "See a doctor for respiratory illness after travel to Middle East."
    },
    "sars": {
        "name": "SARS",
        "type": "Viral Infection",
        "symptoms": ["High fever", "Headache", "Diarrhea", "Pneumonia"],
        "causes": ["SARS-CoV"],
        "prevention": ["Isolation of cases", "Hygiene"],
        "when_to_see_doctor": "Seek care for severe respiratory distress."
    },
    "west_nile": {
        "name": "West Nile Virus",
        "type": "Viral Infection",
        "symptoms": ["Fever", "Headache", "Body aches", "Rash", "Stiff neck (can be severe)"],
        "causes": ["West Nile virus via mosquito"],
        "prevention": ["Mosquito control"],
        "when_to_see_doctor": "See a doctor for severe headache or confusion."
    },
    "histoplasmosis": {
        "name": "Histoplasmosis",
        "type": "Fungal Infection",
        "symptoms": ["Fever", "Cough", "Fatigue", "Chest pain"],
        "causes": ["Histoplasma fungus (bird/bat droppings)"],
        "prevention": ["Avoid disturbing soil/droppings", "Wear mask"],
        "when_to_see_doctor": "See a doctor for flu-like symptoms after exposure to soil/droppings."
    },
    "candidiasis": {
        "name": "Candidiasis (Invasive)",
        "type": "Fungal Infection",
        "symptoms": ["Fever", "Chills", "Does not improve with antibiotics"],
        "causes": ["Candida yeast entering bloodstream"],
        "prevention": ["Good hygiene", "Proper catheter care"],
        "when_to_see_doctor": "Seek hospital care for persistent fever in immunocompromised."
    },
    "aspergillosis": {
        "name": "Aspergillosis",
        "type": "Fungal Infection",
        "symptoms": ["Coughing blood", "Fever", "Shortness of breath", "Chest pain"],
        "causes": ["Aspergillus mold"],
        "prevention": ["Avoid dusty areas", "Wear N95 mask"],
        "when_to_see_doctor": "See a doctor for respiratory symptoms if immunocompromised."
    },
    "cryptococcosis": {
        "name": "Cryptococcosis",
        "type": "Fungal Infection",
        "symptoms": ["Headache", "Fever", "Neck pain", "Sensitivity to light"],
        "causes": ["Cryptococcus neoformans"],
        "prevention": ["Avoid bird droppings"],
        "when_to_see_doctor": "See a doctor for fungal meningitis symptoms."
    },
    "pneumocystis": {
        "name": "Pneumocystis Pneumonia (PCP)",
        "type": "Fungal Infection",
        "symptoms": ["Dry cough", "Fever", "Difficulty breathing", "Fatigue"],
        "causes": ["Pneumocystis jirovecii"],
        "prevention": ["Prophylactic meds for HIV/AIDS"],
        "when_to_see_doctor": "See a doctor for pneumonia symptoms if immune system is weak."
    },
    "creutzfeldt_jakob": {
        "name": "Creutzfeldt-Jakob Disease (CJD)",
        "type": "Prion Disease",
        "symptoms": ["Rapid dementia", "Personality changes", "Muscle stiffness", "Jerky movements"],
        "causes": ["Abnormal prion proteins"],
        "prevention": ["No prevention for sporadic; avoid contaminated tissue"],
        "when_to_see_doctor": "See a neurologist for rapid cognitive decline."
    },
    "kuru": {
        "name": "Kuru",
        "type": "Prion Disease",
        "symptoms": ["Tremors", "Loss of coordination", "Difficulty walking", "Laughter outbursts"],
        "causes": ["Cannibalism (consumption of infected brain tissue)"],
        "prevention": ["Avoid cannibalism"],
        "when_to_see_doctor": "Rarely seen today; seek Neuro care for ataxia."
    },
    "scabies": {
        "name": "Scabies",
        "type": "Parasitic Infestation",
        "symptoms": ["Intense itching (night)", "Pimple-like rash", "Burrow tracks on skin"],
        "causes": ["Sarcoptes scabiei mite"],
        "prevention": ["Avoid skin contact with infected", "Wash bedding hot"],
        "when_to_see_doctor": "See a doctor for severe itching/rash."
    },
    "tapeworm": {
        "name": "Tapeworm Infection",
        "type": "Parasitic Infection",
        "symptoms": ["Nausea", "Weakness", "Loss of appetite", "Abdominal pain", "Weight loss"],
        "causes": ["Ingesting raw/undercooked meat with larvae"],
        "prevention": ["Cook meat thoroughly", "Wash hands"],
        "when_to_see_doctor": "See a doctor for worms in stool or unexplained weight loss."
    },
    "hookworm": {
        "name": "Hookworm",
        "type": "Parasitic Infection",
        "symptoms": ["Itchy rash (entry site)", "Abdominal pain", "Diarrhea", "Anemia"],
        "causes": ["Larvae penetrate skin from soil"],
        "prevention": ["Wear shoes outdoors", "Sanitation"],
        "when_to_see_doctor": "See a doctor for anemia or persistent digestive issues."
    },
    "ascariasis": {
        "name": "Ascariasis",
        "type": "Parasitic Infection",
        "symptoms": ["Abdominal pain", "Vomiting worms", "Coughing/wheezing (lung phase)"],
        "causes": ["Ingesting illness eggs (Ascaris lumbricoides)"],
        "prevention": ["Standard hygiene", "Wash produce"],
        "when_to_see_doctor": "See a doctor for worms in vomit/stool."
    }
}

new_items = {}
count = 0
for k, v in CANDIDATES.items():
    if k not in DISEASE_DATABASE:
        new_items[k] = v
        count += 1

if count > 0:
    print(f"Adding {count} unique new diseases to database...")
    file_path = "disease_database.py"

    with open(file_path, "a") as f:
        f.write("\n\n# Adding more unique diseases\n")
        f.write(f"DISEASE_DATABASE.update({json.dumps(new_items, indent=4)})\n")
    print("Success.")
else:
    print("All candidates were already in the database. No new additions.")
