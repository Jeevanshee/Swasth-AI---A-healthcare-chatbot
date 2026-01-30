import json
from disease_database import DISEASE_DATABASE

# New diseases data
NEW_DISEASES = {
    "celiac_disease": {
       "name": "Celiac Disease",
       "type": "Autoimmune Disorder",
       "symptoms": ["Diarrhea", "Bloating and gas", "Fatigue", "Weight loss", "Iron-deficiency anemia", "Constipation", "Depression"],
       "causes": ["Gluten ingestion triggering immune response", "Genetics (HLA-DQ2 and HLA-DQ8 genes)", "Infant feeding practices", "Gastrointestinal infections"],
       "prevention": ["Strict gluten-free diet (wheat, barley, rye)", "Read food labels carefully", "Avoid cross-contamination"],
       "when_to_see_doctor": "See a doctor if you have persistent digestive discomfort or diarrhea for more than two weeks."
    },
    "sjogrens_syndrome": {
       "name": "Sjogren's Syndrome",
       "type": "Autoimmune Disorder",
       "symptoms": ["Dry eyes", "Dry mouth", "Joint pain", "Swelling", "Stiffness", "Swollen salivary glands", "Skin rashes", "Vaginal dryness"],
       "causes": ["Unknown (genetic and environmental factors)", "Viral infections (EBV, Hepatitis C)", "Hormonal factors"],
       "prevention": ["No known way to prevent", "Manage symptoms early", "Regular dental and eye checkups"],
       "when_to_see_doctor": "See a doctor for persistent dry eyes, dry mouth, or enlarged salivary glands."
    },
    "addisons_disease": {
       "name": "Addison's Disease",
       "type": "Endocrine Disorder",
       "symptoms": ["Extreme fatigue", "Weight loss", "Darkening of skin (hyperpigmentation)", "Low blood pressure", "Salt craving", "Hypoglycemia", "Nausea"],
       "causes": ["Damage to adrenal glands", "Autoimmune response", "Tuberculosis", "Infections of adrenal glands", "Cancer spreading to adrenals"],
       "prevention": ["Cannot be prevented if autoimmune", "Treat tuberculosis early", "Identify adrenal risks"],
       "when_to_see_doctor": "See a doctor if you have darkening skin, severe fatigue, or unintentional weight loss."
    },
    "kawasaki_disease": {
       "name": "Kawasaki Disease",
       "type": "Vasculitis",
       "symptoms": ["High fever for 5+ days", "Rash", "Swelling of hands and feet", "Red eyes", "Swollen lymph nodes", "Strawberry tongue"],
       "causes": ["Unknown", "Likely infectious trigger in genetically predisposed children", "Not contagious"],
       "prevention": ["None known"],
       "when_to_see_doctor": "Seek immediate care for a child with fever lasting more than 3 days and other symptoms."
    },
    "huntingtons_disease": {
       "name": "Huntington's Disease",
       "type": "Genetic Neurodegenerative Disorder",
       "symptoms": ["Involuntary jerking/writhing (chorea)", "Muscle problems", "Slow/abnormal eye movements", "Difficulty speaking/swallowing", "Cognitive decline"],
       "causes": ["Inherited defect in a single gene (HTT gene)"],
       "prevention": ["Genetic counseling", "IVF with preimplantation genetic diagnosis"],
       "when_to_see_doctor": "See a neurologist if you notice changes in motor control, mood, or mental abilities."
    },
    "hemochromatosis": {
       "name": "Hemochromatosis",
       "type": "Genetic Disorder",
       "symptoms": ["Joint pain", "Abdominal pain", "Fatigue", "Weakness", "Diabetes", "Loss of sex drive", "Heart failure"],
       "causes": ["HFE gene mutation causing excess iron absorption"],
       "prevention": ["Genetic testing", "Avoid iron supplements", "Limit vitamin C (increases iron absorption)", "Avoid alcohol"],
       "when_to_see_doctor": "See a doctor for persistent joint pain, fatigue, or abdominal pain."
    },
    "marfan_syndrome": {
       "name": "Marfan Syndrome",
       "type": "Genetic Connective Tissue Disorder",
       "symptoms": ["Tall and slender build", "Disproportionately long arms/legs/fingers", "Breastbone protrusion/indentation", "High arched palate", "Murmurs"],
       "causes": ["Mutation in FBN1 gene"],
       "prevention": ["Genetic counseling", "Regular heart monitoring"],
       "when_to_see_doctor": "See a doctor if you have Marfan physical traits or family history."
    },
    "turner_syndrome": {
        "name": "Turner Syndrome",
        "type": "Chromosomal Condition",
        "symptoms": ["Short stature", "Slowed growth", "No growth spurts", "Delayed puberty", "Hearing loss", "Heart defects"],
        "causes": ["Missing or incomplete X chromosome (affects females)"],
        "prevention": ["Cannot be prevented"],
        "when_to_see_doctor": "Pediatric checkups often identify this; see a doctor for growth concerns."
    },
    "klinefelter_syndrome": {
        "name": "Klinefelter Syndrome",
        "type": "Chromosomal Condition",
        "symptoms": ["Low testosterone", "Reduced muscle mass", "Little facial/body hair", "Enlarged breast tissue", "Infertility"],
        "causes": ["Extra X chromosome in males (XXY)"],
        "prevention": ["Cannot be prevented"],
        "when_to_see_doctor": "See a doctor for delayed puberty or infertility concerns."
    },
    "pcos": {
        "name": "Polycystic Ovary Syndrome (PCOS)",
        "type": "Hormonal Disorder",
        "symptoms": ["Irregular periods", "Excess androgen (facial hair, acne)", "Polycystic ovaries", "Weight gain", "Thinning hair"],
        "causes": ["Excess insulin", "Low-grade inflammation", "Heredity", "Excess androgen production"],
        "prevention": ["Maintain healthy weight", "Limit carbohydrates", "Exercise regularly"],
        "when_to_see_doctor": "See a doctor for irregular periods or if you are struggling to get pregnant."
    },
    "endometriosis": {
        "name": "Endometriosis",
        "type": "Gynecological Condition",
        "symptoms": ["Painful periods (dysmenorrhea)", "Pain during intercourse", "Pain with bowel movements", "Excessive bleeding", "Infertility"],
        "causes": ["Retrograde menstruation", "Transformation of peritoneal cells", "Embryonic cell transformation", "Surgical scar implantation"],
        "prevention": ["Lowering estrogen levels", "Exercise", "Avoiding alcohol and caffeine"],
        "when_to_see_doctor": "See a doctor for severe pelvic pain or infertility."
    },
    "fibromyalgia": {
        "name": "Fibromyalgia",
        "type": "Chronic Pain Disorder",
        "symptoms": ["Widespread musculoskeletal pain", "Fatigue", "Sleep disturbances", "Memory issues (fibro fog)", "Mood issues"],
        "causes": ["Genetics", "Infections", "Physical or emotional trauma"],
        "prevention": ["Reduce stress", "Get enough sleep", "Maintain healthy lifestyle", "Exercise"],
        "when_to_see_doctor": "See a doctor for widespread pain lasting more than 3 months."
    },
    "chronic_fatigue_syndrome": {
        "name": "Chronic Fatigue Syndrome (ME/CFS)",
        "type": "Neurological/Immune Disorder",
        "symptoms": ["Extreme fatigue not improved by rest", "Post-exertional malaise", "Sleep problems", "Difficulty concentrating", "Dizziness"],
        "causes": ["Viral infections", "Immune system problems", "Hormonal imbalances", "Physical/emotional trauma"],
        "prevention": ["Manage stress", "Avoid overexertion", "Maintain healthy sleep"],
        "when_to_see_doctor": "See a doctor for persistent, unexplained fatigue interfering with daily life."
    },
    "lyme_disease": {
         "name": "Lyme Disease",
         "type": "Bacterial Infection",
         "symptoms": ["Bull's-eye rash (erythema migrans)", "Fever", "Chills", "Fatigue", "Body aches", "Headache", "Neck stiffness"],
         "causes": ["Borrelia burgdorferi bacteria via tick bite"],
         "prevention": ["Bug spray with DEET", "Cover up in wooded areas", "Check for ticks daily"],
         "when_to_see_doctor": "See a doctor if you were bitten by a tick and have a rash or flu-like symptoms."
    },
    "tetanus": {
        "name": "Tetanus",
        "type": "Bacterial Infection",
        "symptoms": ["Jaw cramping (lockjaw)", "Muscle spasms", "Painful muscle stiffness", "Trouble swallowing", "Seizures", "Fever"],
        "causes": ["Clostridium tetani bacteria entering through cuts/wounds"],
        "prevention": ["Tetanus vaccination (DTaP, Tdap) every 10 years", "Clean wounds immediately"],
        "when_to_see_doctor": "Seek emergency care for deep or dirty wounds if not vaccinated within 5 years."
    },
    "rabies": {
        "name": "Rabies",
        "type": "Viral Infection",
        "symptoms": ["Fever", "Headache", "Excess salivation", "Muscle spasms", "Paralysis", "Mental confusion", "Fear of water (hydrophobia)"],
        "causes": ["Rabies virus transmitted by animal bite (dogs, bats, raccoons)"],
        "prevention": ["Vaccinate pets", "Avoid wild animals", "Rabies vaccine immediately after suspect bite"],
        "when_to_see_doctor": "Seek IMMEDIATE emergency care after any animal bite."
    },
    "cholera": {
        "name": "Cholera",
        "type": "Bacterial Infection",
        "symptoms": ["Severe watery diarrhea", "Vomiting", "Leg cramps", "Dehydration", "Shock"],
        "causes": ["Vibrio cholerae bacteria in contaminated water/food"],
        "prevention": ["Drink safe/boiled water", "Wash hands often", "Eat cooked hot food", "Cholera vaccine (travelers)"],
        "when_to_see_doctor": "Seek immediate care for severe watery diarrhea to prevent dehydration."
    },
    "typhoid": {
        "name": "Typhoid Fever",
        "type": "Bacterial Infection",
        "symptoms": ["High fever", "Headache", "Stomach pain", "Constipation or diarrhea", "Rash (rose spots)", "Weakness"],
        "causes": ["Salmonella Typhi bacteria via contaminated food/water"],
        "prevention": ["Typhoid vaccine", "Drink safe water", "Eat cooked food"],
        "when_to_see_doctor": "See a doctor for persistent high fever, especially after travel."
    },
    "dengue": {
        "name": "Dengue Fever",
        "type": "Viral Infection",
        "symptoms": ["High fever", "Severe headache", "Pain behind eyes", "Joint and bone pain", "Rash", "Bleeding gums"],
        "causes": ["Dengue virus transmitted by Aedes mosquitoes"],
        "prevention": ["Mosquito repellent", "Screens on windows", "Eliminate standing water", "Cover up"],
        "when_to_see_doctor": "See a doctor for high fever with severe joint pain. Seek emergency care for severe abdominal pain or bleeding."
    },
    "malaria": {
        "name": "Malaria",
        "type": "Parasitic Infection",
        "symptoms": ["Fever", "Chills", "Sweats", "Headache", "Nausea", "Vomiting", "Body aches"],
        "causes": ["Plasmodium parasite transmitted by Anopheles mosquitoes"],
        "prevention": ["Antimalarial medication", "Mosquito nets", "Insect repellent", "Long sleeves/pants"],
        "when_to_see_doctor": "See a doctor immediately for fever after visiting a malaria-risk area."
    },
    "chikungunya": {
        "name": "Chikungunya",
        "type": "Viral Infection",
        "symptoms": ["Fever", "Severe joint pain", "Muscle pain", "Headache", "Fatigue", "Rash"],
        "causes": ["Chikungunya virus via mosquito bite"],
        "prevention": ["Mosquito control", "Repellent", "Protective clothing"],
        "when_to_see_doctor": "See a doctor for sudden high fever and severe joint pain."
    },
    "zika": {
        "name": "Zika Virus",
        "type": "Viral Infection",
        "symptoms": ["Mild fever", "Rash", "Joint pain", "Red eyes (conjunctivitis)"],
        "causes": ["Zika virus via mosquito bite", "Sexual transmission", "Mother to fetus"],
        "prevention": ["Prevent mosquito bites", "Safe sex practices"],
        "when_to_see_doctor": "See a doctor if pregnant and exposed, or if symptoms develop."
    },
    "yellow_fever": {
         "name": "Yellow Fever",
         "type": "Viral Infection",
         "symptoms": ["Fever", "Headache", "Muscle pain", "Jaundice (yellow skin/eyes)", "Bleeding"],
         "causes": ["Yellow fever virus via mosquito bite"],
         "prevention": ["Yellow fever vaccine", "Mosquito protection"],
         "when_to_see_doctor": "Seek emergency care for jaundice, bleeding, or severe abdominal pain."
    },
    "ebola": {
        "name": "Ebola",
        "type": "Viral Hemorrhagic Fever",
        "symptoms": ["Fever", "Severe headache", "Muscle pain", "Weakness", "Fatigue", "Diarrhea", "Vomiting", "Unexplained bleeding"],
        "causes": ["Ebolavirus direct contact with body fluids"],
        "prevention": ["Avoid areas of outbreak", "Avoid contact with blood/fluids", "Hygiene"],
        "when_to_see_doctor": "Seek IMMEDIATE isolation and medical care if exposed and symptomatic."
    },
    "hantavirus": {
        "name": "Hantavirus Pulmonary Syndrome",
        "type": "Viral Infection",
        "symptoms": ["Fatigue", "Fever", "Muscle aches", "Headache", "Dizziness", "Chills", "Respiratory distress"],
        "causes": ["Inhaling virus from rodent droppings/urine"],
        "prevention": ["Control rodent infestation", "Wear mask when cleaning rodent areas", "Seal holes in home"],
        "when_to_see_doctor": "Seek emergency care for difficulty breathing, especially after rodent exposure."
    },
    "leptospirosis": {
        "name": "Leptospirosis",
        "type": "Bacterial Infection",
        "symptoms": ["High fever", "Headache", "Chills", "Muscle aches", "Vomiting", "Jaundice", "Red eyes"],
        "causes": ["Leptospira bacteria in water/soil contaminated by animal urine"],
        "prevention": ["Avoid swimming in contaminated water", "Wear protective clothing/footwear", "Rodent control"],
        "when_to_see_doctor": "See a doctor for flu-like symptoms after exposure to potentially contaminated water."
    },
    "meningitis": {
        "name": "Meningitis",
        "type": "Infection (Viral/Bacterial)",
        "symptoms": ["Sudden high fever", "Stiff neck", "Severe headache", "Nausea", "Confusion", "Sensitivity to light"],
        "causes": ["Bacteria (Neisseria meningitidis), Viruses, Fungi"],
        "prevention": ["Vaccination (MenACWY, MenB)", "Good hygiene", "Don't share drinks"],
        "when_to_see_doctor": "Seek emergency care for stiff neck, high fever, and severe headache."
    },
    "encephalitis": {
        "name": "Encephalitis",
        "type": "Inflammation of Brain",
        "symptoms": ["Headache", "Fever", "Aches", "Fatigue", "Confusion", "Seizures", "Loss of sensation"],
        "causes": ["Viral infections (Herpes simplex, West Nile)", "Autoimmune reaction"],
        "prevention": ["Vaccination (measles, mumps, rubella)", "Mosquito protection"],
        "when_to_see_doctor": "Seek emergency care for severe headache, confusion, or seizures."
    },
    "sepsis": {
        "name": "Sepsis",
        "type": "Medical Emergency",
        "symptoms": ["High heart rate", "Low blood pressure", "Fever/shivering", "Confusion", "Shortness of breath", "Extreme pain"],
        "causes": ["Body's extreme response to an infection (bacterial, viral, fungal)"],
        "prevention": ["Treat infections early", "Good hygiene", "Vaccinations"],
        "when_to_see_doctor": "CALL 911 IMMEDIATELY. Sepsis is life-threatening."
    },
    "glaucoma": {
        "name": "Glaucoma",
        "type": "Eye Disease",
        "symptoms": ["Patchy blind spots", "Tunnel vision", "Severe headache", "Eye pain", "Blurred vision", "Halos around lights"],
        "causes": ["High eye pressure damaging optic nerve", "Genetics", "Age"],
        "prevention": ["Regular eye exams", "Eye protection", "Exercise"],
        "when_to_see_doctor": "Seek immediate care for severe eye pain and vision loss."
    },
    "cataracts": {
        "name": "Cataracts",
        "type": "Eye Disease",
        "symptoms": ["Clouded/blurred vision", "Difficulty seeing at night", "Sensitivity to light", "Fading colors", "Double vision"],
        "causes": ["Aging", "Diabetes", "UV exposure", "Smoking", "Obesity"],
        "prevention": ["Regular eye exams", "Quit smoking", "Sunglasses (UV protect)", "Manage health problems"],
        "when_to_see_doctor": "See a doctor when vision changes interfere with daily activities."
    },
    "macular_degeneration": {
        "name": "Macular Degeneration",
        "type": "Eye Disease",
        "symptoms": ["Blurred/fuzzy vision", "Straight lines look wavy", "Dark/empty area in center of vision", "Difficulty recognizing faces"],
        "causes": ["Aging", "Genetics", "Smoking", "Obesity"],
        "prevention": ["Don't smoke", "Healthy diet (leafy greens, fish)", "Manage blood pressure", "Exercise"],
        "when_to_see_doctor": "See an eye doctor immediately for changes in central vision."
    },
    "tinnitus": {
        "name": "Tinnitus",
        "type": "Hearing Condition",
        "symptoms": ["Ringing, buzzing, or hissing in ears", "Clicking or roaring sound"],
        "causes": ["Loud noise exposure", "Earwax blockage", "Age-related hearing loss", "Ear bone changes", "Medications"],
        "prevention": ["Hearing protection", "Limit volume", "Cardiovascular health"],
        "when_to_see_doctor": "See a doctor if tinnitus is sudden, only in one ear, or accompanied by dizziness/hearing loss."
    },
    "vertigo": {
        "name": "Vertigo",
        "type": "Vestibular Disorder",
        "symptoms": ["Sensation of spinning", "Dizziness", "Loss of balance", "Nausea", "Vomiting"],
        "causes": ["BPPV (inner ear crystals)", "Meniere's disease", "Vestibular neuritis", "Migraines"],
        "prevention": ["Move slowly", "Sit down when dizzy", "Hydration", "Avoid tobacco/alcohol"],
        "when_to_see_doctor": "See a doctor for recurrent dizziness or severe vertigo preventing walking."
    },
    "kidney_stones": {
        "name": "Kidney Stones",
        "type": "Urological Condition",
        "symptoms": ["Severe sharp pain in side/back", "Pain radiating to groin", "Blood in urine", "Nausea", "Fever (if infected)"],
        "causes": ["Dehydration", "High protein/salt/sugar diet", "Obesity", "Digestive diseases"],
        "prevention": ["Drink water throughout the day", "Eat fewer oxalate-rich foods", "Reduce salt and animal protein"],
        "when_to_see_doctor": "Seek care for severe pain, blood in urine, or difficulty passing urine."
    },
    "gout": {
        "name": "Gout",
        "type": "Arthritis",
        "symptoms": ["Intense joint pain (often big toe)", "Lingering discomfort", "Inflammation and redness", "Limited range of motion"],
        "causes": ["Excess uric acid", "Genetics", "Diet (meat, alcohol, sugar)", "Obesity"],
        "prevention": ["Limit alcohol/sweetened drinks", "Limit purine-rich foods", "Maintain healthy weight", "Drink water"],
        "when_to_see_doctor": "See a doctor for sudden, intense joint pain and fever."
    },
    "psoriasis": {
        "name": "Psoriasis",
        "type": "Autoimmune Skin Disease",
        "symptoms": ["Red patches of skin with silvery scales", "Dry, cracked skin", "Itching, burning, soreness", "Thickened, pitted nails"],
        "causes": ["Immune system attacking healthy skin cells", "Triggers: stress, cold, injury, meds"],
        "prevention": ["Avoid triggers", "Moisturize", "Manage stress", "Avoid cold/dry weather"],
        "when_to_see_doctor": "See a doctor if widespread, painful, or causing joint problems."
    },
    "eczema": {
        "name": "Eczema (Atopic Dermatitis)",
        "type": "Skin Condition",
        "symptoms": ["Dry skin", "Itching (severe at night)", "Red to brownish-gray patches", "Small raised bumps", "Cracked/scaly skin"],
        "causes": ["Gene variation", "Immune system dysfunction", "Triggers: soaps, allergens, stress"],
        "prevention": ["Moisturize twice daily", "Identify triggers", "Take shorter/cooler showers", "Use gentle soaps"],
        "when_to_see_doctor": "See a doctor if affecting sleep or daily activities, or if skin looks infected."
    },
    "acne": {
        "name": "Acne",
        "type": "Skin Condition",
        "symptoms": ["Whiteheads", "Blackheads", "Small red tender bumps", "Pimples", "Large, solid, painful lumps (nodules)"],
        "causes": ["Excess oil production", "Hair follicles clogged", "Bacteria", "Inflammation", "Hormonal changes"],
        "prevention": ["Wash face twice daily", "Don't scrub harsh", "Use non-comedogenic products", "Keep hands off face"],
        "when_to_see_doctor": "See a dermatologist if over-the-counter products don't work or acne is severe."
    },
    "rosacea": {
        "name": "Rosacea",
        "type": "Skin Condition",
        "symptoms": ["Facial redness", "Swollen red bumps", "Eye problems", "Enlarged nose"],
        "causes": ["Unknown", "Hereditary", "Immune system factors", "Triggers: hot drinks, spicy food, alcohol"],
        "prevention": ["Identify and avoid triggers", "Sun protection", "Gentle skin care"],
        "when_to_see_doctor": "See a doctor for persistent redness to prevent worsening."
    },
    "alopecia_areata": {
        "name": "Alopecia Areata",
        "type": "Autoimmune Hair Loss",
        "symptoms": ["Patchy hair loss (coin-sized)", "Exclamation mark hairs", "Nail changes (dents/pits)"],
        "causes": ["Immune system attacks hair follicles", "Genetics", "Stress"],
        "prevention": ["No known prevention", "Reduce stress"],
        "when_to_see_doctor": "See a doctor for sudden patchy hair loss."
    },
    "scoliosis": {
        "name": "Scoliosis",
        "type": "Musculoskeletal Condition",
        "symptoms": ["Uneven shoulders", "One shoulder blade prominent", "Uneven waist", "One hip higher than other"],
        "causes": ["Unknown (idiopathic)", "Cerebral palsy", "Muscular dystrophy", "Birth defects"],
        "prevention": ["Cannot be prevented", "Early detection helps management"],
        "when_to_see_doctor": "See a doctor if you notice signs of curvature in the spine."
    },
    "osteoporosis": {
        "name": "Osteoporosis",
        "type": "Bone Disease",
        "symptoms": ["Back pain (fractured vertebra)", "Loss of height", "Stooped posture", "Bone fractures easily"],
        "causes": ["Aging", "Hormonal changes (menopause)", "Low calcium/vitamin D", "Sedentary lifestyle", "Medications"],
        "prevention": ["Calcium and Vitamin D", "Weight-bearing exercise", "Avoid smoking/excess alcohol"],
        "when_to_see_doctor": "See a doctor for screening after menopause or if you fracture a bone easily."
    },
    "sciatica": {
        "name": "Sciatica",
        "type": "Nerve Pain",
        "symptoms": ["Pain radiating from spine to leg", "Numbness", "Tingling", "Muscle weakness in leg/foot"],
        "causes": ["Herniated disk", "Bone spur", "Spinal stenosis", "Compression of sciatic nerve"],
        "prevention": ["Regular exercise", "Proper posture", "Good body mechanics when lifting"],
        "when_to_see_doctor": "See a doctor if pain lasts longer than a week, is severe, or follows an injury."
    },
    "plantar_fasciitis": {
        "name": "Plantar Fasciitis",
        "type": "Foot Condition",
        "symptoms": ["Stabbing pain in bottom of heel", "Pain worse in morning", "Pain after exercise"],
        "causes": ["Tension/stress on fascia bowstring", "Obesity", "Running", "Poor shoes", "Flat feet"],
        "prevention": ["Healthy weight", "Supportive shoes", "Don't wear worn-out shoes", "Stretch arches"],
        "when_to_see_doctor": "See a doctor if heel pain persists despite home care."
    },
    "carpal_tunnel": {
         "name": "Carpal Tunnel Syndrome",
         "type": "Nerve Condition",
         "symptoms": ["Tingling or numbness in fingers", "Weakness in hand", "Dropping objects"],
         "causes": ["Pressure on median nerve", "Repetitive hand motions", "Anatomy of wrist", "Health conditions"],
         "prevention": ["Take breaks", "Relax grip", "Improve posture", "Keep hands warm"],
         "when_to_see_doctor": "See a doctor for persistent signs to prevent permanent nerve damage."
    },
    "insomnia": {
        "name": "Insomnia",
        "type": "Sleep Disorder",
        "symptoms": ["Difficulty falling asleep", "Waking up during night", "Waking too early", "Daytime tiredness", "Irritability"],
        "causes": ["Stress", "Travel/schedule", "Poor sleep habits", "Eating too much late", "Mental health disorders"],
        "prevention": ["Consistent sleep schedule", "Active lifestyle", "Check medications", "Limit naps", "Limit caffeine/alcohol"],
        "when_to_see_doctor": "See a doctor if insomnia makes it hard to function during the day."
    },
    "sleep_apnea": {
        "name": "Sleep Apnea",
        "type": "Sleep Disorder",
        "symptoms": ["Loud snoring", "Episodes of stopped breathing", "Gasping for air", "Morning headache", "Excessive daytime sleepiness"],
        "causes": ["Obesity", "Thick neck", "Narrow airway", "Male gender", "Age", "Family history"],
        "prevention": ["Lose excess weight", "Exercise", "Avoid alcohol/sedatives", "Don't smoke", "Sleep on side"],
        "when_to_see_doctor": "See a doctor for loud snoring or fatigue to prevent heart problems."
    },
    "narcolepsy": {
        "name": "Narcolepsy",
        "type": "Neurological Sleep Disorder",
        "symptoms": ["Excessive daytime sleepiness", "Sudden loss of muscle tone (cataplexy)", "Sleep paralysis", "Hallucinations"],
        "causes": ["Low hypocretin", "Autoimmune reaction", "Genetics"],
        "prevention": ["Cannot be prevented", "Lifestyle adjustments help management"],
        "when_to_see_doctor": "See a doctor for uncontrollable sleepiness affecting safety/life."
    },
    "restless_legs_syndrome": {
        "name": "Restless Legs Syndrome (RLS)",
        "type": "Neurological Disorder",
        "symptoms": ["Uncomfortable sensation in legs", "Urge to move legs", "Worse at night/rest", "Relief with movement"],
        "causes": ["Iron deficiency", "Kidney failure", "Pregnancy", "Heredity"],
        "prevention": ["Treat underlying conditions", "Good sleep hygiene", "Exercise", "Avoid caffeine"],
        "when_to_see_doctor": "See a doctor if symptoms interfere with sleep."
    }
}

def clean_dict_string(d):
    # Helper to format dictionary nicely for file appending
    # We want it to look like code, so we replace python dict syntax slightly if needed
    # but json.dumps is close, we just need to ensure indentation matches
    # Actually, simpler to just iterate and print
    pass

output_str = ""
for key, value in NEW_DISEASES.items():
    output_str += f'    "{key}": ' + "{\n"
    output_str += f'        "name": "{value["name"]}",\n'
    output_str += f'        "type": "{value["type"]}",\n'
    output_str += f'        "symptoms": {json.dumps(value["symptoms"])},\n'
    output_str += f'        "causes": {json.dumps(value["causes"])},\n'
    output_str += f'        "prevention": {json.dumps(value["prevention"])},\n'
    output_str += f'        "when_to_see_doctor": "{value["when_to_see_doctor"]}"\n'
    output_str += "    },\n"

# Append to disease_database.py
file_path = "disease_database.py"

print("Reading existing database file...")
with open(file_path, "r") as f:
    content = f.read()

# Find the end of the dictionary (last closing brace)
# A simple heuristic: find the last occurrence of "}"
last_brace_index = content.rfind("}")

if last_brace_index != -1:
    # We insert before the last brace
    # Need to ensure there is a comma after the previous last item if not present
    prefix = content[:last_brace_index].rstrip()
    if not prefix.endswith(","):
        prefix += ","
    
    new_content = prefix + "\n" + output_str + content[last_brace_index:]
    
    print("Writing updated content...")
    with open(file_path, "w") as f:
        f.write(new_content)
    
    print(f"Successfully added {len(NEW_DISEASES)} new diseases to {file_path}")

else:
    print("Could not find closing brace of dictionary. Aborting.")
