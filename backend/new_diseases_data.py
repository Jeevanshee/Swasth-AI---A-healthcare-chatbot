NEW_DISEASES = {
    "typhoid": {
        "name": "Typhoid Fever",
        "type": "Bacterial Infection",
        "symptoms": ["Prolonged high fever", "Fatigue", "Headache", "Nausea", "Abdominal pain", "Constipation or diarrhea", "Rose-colored rash"],
        "causes": ["Salmonella Typhi bacteria", "Contaminated food or water", "Poor sanitation"],
        "treatments": ["Antibiotics (Ciprofloxacin, Azithromycin)", "Fluids and hydration", "Rest", "Healthy diet"],
        "prevention": ["Vaccination", "Caring for extensive hygiene", "Drinking safe water (boiled or bottled)", "Eating cooked foods"],
        "when_to_see_doctor": "See a doctor immediately if you suspect typhoid, especially after traveling. High fever requires urgent care."
    },
    "cholera": {
        "name": "Cholera",
        "type": "Bacterial Infection",
        "symptoms": ["Severe watery diarrhea", "Vomiting", "Leg cramps", "Dehydration", "Rapid heart rate", "Low blood pressure"],
        "causes": ["Vibrio cholerae bacteria", "Contaminated water", "Raw or undercooked shellfish"],
        "treatments": ["Oral rehydration salts (ORS)", "Intravenous fluids (severe cases)", "Zinc supplements", "Antibiotics"],
        "prevention": ["Drink safe water", "Wash hands with soap", "Use proper toilets", "Cook food well", "Cholera vaccines"],
        "when_to_see_doctor": "Severe diarrhea can be fatal within hours. Seek emergency medical help immediately."
    },
    "ibs": {
        "name": "Irritable Bowel Syndrome (IBS)",
        "type": "Gastrointestinal Disorder",
        "symptoms": ["Abdominal pain", "Cramping", "Bloating", "Gas", "Diarrhea or constipation (or both)", "Mucus in stool"],
        "causes": ["Muscle contractions in intestine", "Nervous system abnormalities", "Severe infection", "Stress", "Changes in gut microbes"],
        "treatments": ["Dietary changes (Low FODMAP)", "Fiber supplements", "Anti-diarrheal medications", "Antispasmodics", "Probiotics", "Stress management"],
        "prevention": ["Avoid trigger foods", "Drink plenty of fluids", "Exercise regularly", "Get enough sleep"],
        "when_to_see_doctor": "See a doctor if you have persistent changes in bowel habits or other symptoms of IBS."
    },
    "crohns_disease": {
        "name": "Crohn's Disease",
        "type": "Inflammatory Bowel Disease (IBD)",
        "symptoms": ["Diarrhea", "Fever", "Fatigue", "Abdominal pain and cramping", "Blood in stool", "Mouth sores", "Reduced appetite", "Weight loss"],
        "causes": ["Immune system malfunction", "Heredity", "Smoking", "Environmental factors"],
        "treatments": ["Anti-inflammatory drugs (Corticosteroids)", "Immune system suppressors", "Biologics", "Antibiotics", "Nutrition therapy", "Surgery"],
        "prevention": ["Quit smoking", "Eat a healthy diet", "Manage stress (may reduce flare-ups, not prevent disease)"],
        "when_to_see_doctor": "Consult a doctor if you have persistent changes in bowel habits, blood in stool, or unexplained weight loss."
    },
    "ulcerative_colitis": {
        "name": "Ulcerative Colitis",
        "type": "Inflammatory Bowel Disease (IBD)",
        "symptoms": ["Diarrhea, often with blood or pus", "Abdominal pain and cramping", "Rectal pain", "Rectal bleeding", "Urgency to defecate", "Fatigue", "Fever"],
        "causes": ["Abnormal immune response", "Genetics", "Microbiome", "Environmental triggers"],
        "treatments": ["Anti-inflammatory drugs", "Immune system suppressors", "Biologics", "Pain relievers", "Surgery (colectomy)"],
        "prevention": ["No known prevention", "Manage stress and diet to control flare-ups"],
        "when_to_see_doctor": "Seek medical attention for severe abdominal pain, persistent diarrhea, or heavy rectal bleeding."
    },
    "impetigo": {
        "name": "Impetigo",
        "type": "Skin Infection",
        "symptoms": ["Red sores that rupture", "Oozing honey-colored crusts", "Itching", "Sores around nose and mouth"],
        "causes": ["Staphylococcus aureus bacteria", "Streptococcus pyogenes bacteria", "Direct contact with sores", "Touching contaminated items"],
        "treatments": ["Topical antibiotics (Mupirocin)", "Oral antibiotics (for widespread cases)", "Gentle cleaning of sores"],
        "prevention": ["Good hygiene", "Wash scrapes and cuts", "Avoid sharing towels", "Wash hands typically"],
        "when_to_see_doctor": "See a doctor if sores spread or don't heal with home care."
    },
    "scabies": {
        "name": "Scabies",
        "type": "Parasitic Infestation",
        "symptoms": ["Intense itching (worse at night)", "Thin, irregular burrow tracks on skin", "Tiny blisters or bumps"],
        "causes": ["Sarcoptes scabiei mite", "Skin-to-skin contact", "Sharing clothing or bedding"],
        "treatments": ["Prescription creams (Permethrin)", "Oral medications (Ivermectin)", "Washing all clothes/bedding in hot water"],
        "prevention": ["Avoid direct skin contact with infected person", "Don't share clothes or towels"],
        "when_to_see_doctor": "Visit a doctor if you have intense itching or a rash that tracks."
    },
    "ringworm": {
        "name": "Ringworm (Tinea Corporis)",
        "type": "Fungal Infection",
        "symptoms": ["Ring-shaped scaly patch", "Redness and itching", "Clear or scaly area inside the ring", "Expanding rings"],
        "causes": ["Fungal parasites on skin", "Direct contact with infected person/animal", "Touching contaminated surfaces"],
        "treatments": ["Over-the-counter antifungal creams (Clotrimazole, Terbinafine)", "Oral antifungals (severe cases)", "Keep skin clean and dry"],
        "prevention": ["Don't share personal items", "Wash hands after petting animals", "Keep skin dry"],
        "when_to_see_doctor": "See a doctor if the rash doesn't improve after 2 weeks of OTC treatment or spreads."
    },
    "athletes_foot": {
        "name": "Athlete's Foot (Tinea Pedis)",
        "type": "Fungal Infection",
        "symptoms": ["Itching and burning between toes", "Scaly, peeling skin", "Blisters", "Dry, flaky skin on soles"],
        "causes": ["Fungus (dermatophytes)", "Damp socks and shoes", "Walking barefoot in public showers/pools"],
        "treatments": ["OTC antifungal powders/creams", "Prescription antifungals", "Keeping feet dry"],
        "prevention": ["Change socks daily", "Wear shower shoes in public areas", "Dry feet thoroughly"],
        "when_to_see_doctor": "Consult a doctor if you have diabetes or if the infection spreads or causes swelling."
    },
    "urticaria": {
        "name": "Hives (Urticaria)",
        "type": "Skin Reaction",
        "symptoms": ["Red or flesh-colored welts", "Intense itching", "Swelling (angioedema)", "Welts that change shape/size"],
        "causes": ["Allergic reactions (food, meds)", "Infections", "Stress", "Temperature changes", "Exercise"],
        "treatments": ["Antihistamines (Loratadine, Cetirizine)", "Corticosteroids (severe cases)", "Cool compresses", "Loose clothing"],
        "prevention": ["Avoid known triggers", "Manage stress"],
        "when_to_see_doctor": "Seek emergency care if you have trouble breathing or throat swelling. See a doctor if hives are severe or persistent."
    },
    "macular_degeneration": {
        "name": "Age-Related Macular Degeneration (AMD)",
        "type": "Eye Disease",
        "symptoms": ["Blurred or fuzzy vision", "Straight lines appear wavy", "Dark, blurry areas in center of vision", "Difficulty recognizing faces"],
        "causes": ["Aging", "Genetics", "Smoking", "Obesity", "Cardiovascular disease"],
        "treatments": ["AREDS2 vitamins", "Anti-VEGF injections", "Laser therapy", "Low vision aids"],
        "prevention": ["Don't smoke", "Exercise regularly", "Eat green leafy vegetables and fish", "Wear sunglasses"],
        "when_to_see_doctor": "See an eye doctor immediately if you notice changes in your central vision."
    },
    "dry_eye_syndrome": {
        "name": "Dry Eye Syndrome",
        "type": "Eye Condition",
        "symptoms": ["Stinging or burning eyes", "Stringy mucus", "Sensitivity to light", "Eye redness", "Feeling of something in eye", "Blurred vision"],
        "causes": ["Aging", "Screen use", "Medications", "Medical conditions (Sjogren's)", "Environmental factors (wind, smoke)"],
        "treatments": ["Artificial tears", "Blocking tear ducts", "Prescription eye drops", "Warm compresses", "Eyelid massage"],
        "prevention": ["Blink regularly", "Take screen breaks (20-20-20 rule)", "Use a humidifier", "Wear sunglasses"],
        "when_to_see_doctor": "Consult a doctor if you have prolonged symptoms like red, irritated, tired, or painful eyes."
    },
    "menieres_disease": {
        "name": "Meniere's Disease",
        "type": "Inner Ear Disorder",
        "symptoms": ["Recurring vertigo (spinning sensation)", "Hearing loss", "Tinnitus (ringing in ear)", "Feeling of fullness in ear"],
        "causes": ["Improper fluid drainage in ear", "Autoimmune response", "Genetics", "Viral infection"],
        "treatments": ["Motion sickness medications", "Diuretics", "Rehabilitation therapy", "Hearing aids", "Positive pressure therapy"],
        "prevention": ["Limit salt intake", "Avoid caffeine and alcohol", "Manage stress"],
        "when_to_see_doctor": "See a doctor if you experience vertigo or hearing loss."
    },
    "tinnitus": {
        "name": "Tinnitus",
        "type": "Auditory Symptom",
        "symptoms": ["Ringing, buzzing, roaring, clicking, or hissing in ears"],
        "causes": ["Age-related hearing loss", "Exposure to loud noise", "Earwax blockage", "Bone changes", "Meniere's disease"],
        "treatments": ["Hearing aids", "Sound-masking devices", "Treating underlying cause", "Tinnitus retraining therapy"],
        "prevention": ["Use hearing protection", "Lower volume on headphones", "Cardiovascular health"],
        "when_to_see_doctor": "See a doctor if tinnitus develops suddenly, affects only one ear, or is accompanied by hearing loss or dizziness."
    },
    "scoliosis": {
        "name": "Scoliosis",
        "type": "Musculoskeletal Disorder",
        "symptoms": ["Uneven shoulders", "One shoulder blade prominent", "Uneven waist", "One hip higher than other", "Back pain (severe cases)"],
        "causes": ["Unknown (idiopathic)", "Neuromuscular conditions", "Birth defects", "Injuries"],
        "treatments": ["Observation (mild cases)", "Back braces", "Physical therapy", "Spinal fusion surgery (severe cases)"],
        "prevention": ["No known prevention for idiopathic scoliosis"],
        "when_to_see_doctor": "Consult a doctor if you notice signs of scoliosis in your child or yourself."
    },
    "osteoporosis": {
        "name": "Osteoporosis",
        "type": "Bone Disease",
        "symptoms": ["Back pain (fractured vertebra)", "Loss of height over time", "Stooped posture", "Bone fractures typically in hip, wrist, or spine"],
        "causes": ["Aging", "Hormonal changes (menopause)", "Low calcium/vitamin D", "Medications (steroids)", "Sedentary lifestyle"],
        "treatments": ["Bisphosphonates", "Hormone therapy", "Bone-building medications", "Calcium and Vitamin D supplements", "Weight-bearing exercise"],
        "prevention": ["Adequate Calcium and Vitamin D", "Regular exercise", "Avoid smoking and excessive alcohol"],
        "when_to_see_doctor": "See a doctor about screening if you are a postmenopausal woman or have risk factors."
    },
    "rheumatoid_arthritis": {
        "name": "Rheumatoid Arthritis (RA)",
        "type": "Autoimmune Disorder",
        "symptoms": ["Tender, warm, swollen joints", "Joint stiffness worsening in mornings", "Fatigue, fever, and loss of appetite", "Symmetrical joint issues"],
        "causes": ["Immune system attacking synovium", "Genetics", "Environmental factors (smoking, silica)", "Infection (trigger)"],
        "treatments": ["DMARDs (Methotrexate)", "Biologics", "NSAIDs", "Steroids", "Physical therapy", "Surgery"],
        "prevention": ["Quit smoking", "Maintain healthy weight", "Early treatment limits damage"],
        "when_to_see_doctor": "See a doctor if you have persistent discomfort and swelling in your joints."
    },
    "leukemia": {
        "name": "Leukemia",
        "type": "Blood Cancer",
        "symptoms": ["Fever or chills", "Persistent fatigue", "Frequent infections", "Unexplained weight loss", "Swollen lymph nodes", "Easy bleeding/bruising", "Bone pain"],
        "causes": ["Genetic mutations", "Radiation exposure", "Chemical exposure (benzene)", "Smoking", "Family history"],
        "treatments": ["Chemotherapy", "Targeted therapy", "Radiation therapy", "Bone marrow transplant", "Immunotherapy"],
        "prevention": ["Avoid high doses of radiation", "Avoid exposure to benzene", "Quit smoking"],
        "when_to_see_doctor": "See a doctor for persistent signs like fatigue, fever, bone pain, or easy bleeding."
    },
    "lymphoma": {
        "name": "Lymphoma",
        "type": "Lymphatic System Cancer",
        "symptoms": ["Painless swelling of lymph nodes (neck, armpits, groin)", "Persistent fatigue", "Fever", "Night sweats", "Shortness of breath", "Unexplained weight loss"],
        "causes": ["Gene mutations", "Immune system deficiencies", "Autoimmune diseases", "Certain infections (Epstein-Barr)"],
        "treatments": ["Chemotherapy", "Immunotherapy", "Targeted drugs", "Radiation therapy", "Bone marrow transplant", "CAR T-cell therapy"],
        "prevention": ["Avoid HIV/hepatitis infection", "Protect immune health"],
        "when_to_see_doctor": "See a doctor for persistent swollen lymph nodes or other worrying symptoms."
    },
    "prostate_cancer": {
        "name": "Prostate Cancer",
        "type": "Cancer",
        "symptoms": ["Trouble urinating", "Decreased force of urine stream", "Blood in urine", "Blood in semen", "Bone pain", "Unexplained weight loss", "Erectile dysfunction"],
        "causes": ["DNA mutations", "Age (risk rises after 50)", "Race (higher high American men)", "Family history", "Obesity"],
        "treatments": ["Active surveillance", "Surgery (prostatectomy)", "Radiation therapy", "Hormone therapy", "Chemotherapy", "Immunotherapy"],
        "prevention": ["Healthy diet", "Maintain healthy weight", "Regular screening (PSA test)"],
        "when_to_see_doctor": "Discuss screening with your doctor starting at age 50 (or earlier if high risk)."
    },
    "colon_cancer": {
        "name": "Colon Cancer (Colorectal)",
        "type": "Cancer",
        "symptoms": ["Change in bowel habits (diarrhea/constipation)", "Rectal bleeding or blood in stool", "Persistent abdominal discomfort", "Weakness or fatigue", "Unexplained weight loss"],
        "causes": ["DNA mutations in colon cells", "Polyps", "Age", "African-American race", "Inflammatory bowel conditions", "Low-fiber, high-fat diet"],
        "treatments": ["Surgery (polypectomy, colectomy)", "Chemotherapy", "Radiation therapy", "Targeted drug therapy", "Immunotherapy"],
        "prevention": ["Screening (colonoscopy)", "Eat fruits, veg, whole grains", "Limit red meat", "Exercise", "Control weight"],
        "when_to_see_doctor": "See a doctor if you notice persistent changes in bowel habits or blood in your stool."
    },
    "melanoma": {
        "name": "Melanoma",
        "type": "Skin Cancer",
        "symptoms": ["Change in an existing mole", "New unusual pigmented growth", "Asymmetrical mole", "Irregular border", "Color changes", "Diameter > 6mm", "Evolving shape/size"],
        "causes": ["UV radiation (sun, tanning beds)", "Fair skin", "History of sunburn", "Family history", "Weakened immune system"],
        "treatments": ["Surgery to remove tumor", "Immunotherapy", "Targeted therapy", "Radiation therapy", "Chemotherapy"],
        "prevention": ["Avoid midday sun", "Wear sunscreen year-round", "Wear protective clothing", "Avoid tanning lamps", "Regular skin checks"],
        "when_to_see_doctor": "See a dermatologist if you notice any changes in your skin or moles."
    },
    "sleep_apnea": {
        "name": "Sleep Apnea",
        "type": "Sleep Disorder",
        "symptoms": ["Loud snoring", "Episodes of stopped breathing during sleep", "Gasping for air during sleep", "Morning headache", "Excessive daytime sleepiness"],
        "causes": ["Relaxed throat muscles (Obstructive)", "Brain signaling issues (Central)", "Obesity", "Thick neck circumference", "Narrow airway", "Male gender"],
        "treatments": ["CPAP (Continuous Positive Airway Pressure)", "Oral appliances", "Surgery", "Weight loss", "Positional therapy"],
        "prevention": ["Maintain healthy weight", "Exercise", "Avoid alcohol and sedatives", "Don't smoke"],
        "when_to_see_doctor": "Consult a doctor if you snore loudly or feel very tired during the day."
    },
    "narcolepsy": {
        "name": "Narcolepsy",
        "type": "Neurological Sleep Disorder",
        "symptoms": ["Excessive daytime sleepiness", "Sudden loss of muscle tone (cataplexy)", "Sleep paralysis", "Hallucinations falling asleep/waking", "Changes in REM sleep"],
        "causes": ["Lack of hypocretin (brain chemical)", "Autoimmune reaction", "Genetics"],
        "treatments": ["Stimulants (Modafinil)", "SSRI/SNRI antidepressants", "Sodium oxybate", "Scheduled naps"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "See a doctor if you have excessive daytime sleepiness that interferes with your life."
    },
    "als": {
        "name": "ALS (Amyotrophic Lateral Sclerosis)",
        "type": "Neurodegenerative Disease",
        "symptoms": ["Muscle weakness", "Tripping and falling", "Hand weakness", "Slurred speech", "Trouble swallowing", "Muscle cramps and twitching"],
        "causes": ["Gene mutations (mostly sporadic)", "Glutamate imbalance", "Protein handling issues"],
        "treatments": ["Riluzole", "Edaravone", "Physical therapy", "Occupational therapy", "Speech therapy", "Breathing support"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "See a doctor if you have unexplained muscle weakness or trouble walking/speaking."
    },
    "huntingtons_disease": {
        "name": "Huntington's Disease",
        "type": "Genetic Brain Disorder",
        "symptoms": ["Involuntary jerking movements (chorea)", "Muscle problems", "Slow or abnormal eye movements", "Difficulty speaking/swallowing", "Cognitive decline", "Psychiatric symptoms"],
        "causes": ["Inherited genetic defect (single gene)", "Autosomal dominant disorder"],
        "treatments": ["Medications for movement (Tetrabenazine)", "Antipsychotic drugs", "Antidepressants", "Psychotherapy", "Speech/Physical therapy"],
        "prevention": ["Genetic counseling before having children if at risk"],
        "when_to_see_doctor": "See a doctor if you notice changes in your movements, emotional state, or mental ability."
    },
    "sepsis": {
        "name": "Sepsis",
        "type": "Medical Emergency",
        "symptoms": ["High fever or low body temp", "Rapid heart rate", "Rapid breathing", "Confusion/disorientation", "Extreme pain", "Clammy/sweaty skin"],
        "causes": ["Bacterial infection in blood", "Viral or fungal infection", "Pneumonia", "Abdominal infection", "Kidney infection", "Infected wound"],
        "treatments": ["IV antibiotics (immediate)", "IV fluids", "Vasopressors", "Supportive care", "Surgery to remove infection source"],
        "prevention": ["Treat infections early", "Good hygiene", "Vaccinations", "Wound care"],
        "when_to_see_doctor": "Seek emergency care immediately if you suspect sepsis. It is life-threatening."
    },
    "anorexia": {
        "name": "Anorexia Nervosa",
        "type": "Eating Disorder",
        "symptoms": ["Restricted food intake", "Extreme weight loss", "Fear of gaining weight", "Distorted body image", "Excessive exercise", "Dental problems", "Fatigue"],
        "causes": ["Genetics", "Psychological health", "Society/Cultural pressure", "Biological factors"],
        "treatments": ["Psychotherapy", "Nutrition counseling", "Medical monitoring", "Medications (antidepressants)"],
        "prevention": ["Promote healthy body image", "Avoid dieting"],
        "when_to_see_doctor": "See a doctor or mental health professional if you or a loved one has signs of an eating disorder."
    },
    "bulimia": {
        "name": "Bulimia Nervosa",
        "type": "Eating Disorder",
        "symptoms": ["Binge eating episodes", "Purging (vomiting, laxatives)", "Fear of weight gain", "Sore throat", "Swollen salivary glands", "Worn tooth enamel"],
        "causes": ["Genetics", "Emotional health", "Societal expectations"],
        "treatments": ["Psychotherapy (CBT)", "Nutritional education", "Antidepressants (Prozac)"],
        "prevention": ["Reinforce healthy body image", "Discourage crash dieting"],
        "when_to_see_doctor": "Seek professional help if you have symptoms of bulimia. Early treatement is effective."
    },
    "adhd": {
        "name": "ADHD (Attention Deficit Hyperactivity Disorder)",
        "type": "Neurodevelopmental Disorder",
        "symptoms": ["Inattention", "Hyperactivity", "Impulsivity", "Disorganization", "Poor time management", "Difficulty focusing", "Restlessness"],
        "causes": ["Genetics", "Environment (lead exposure)", "Problems during development"],
        "treatments": ["Stimulants (Adderall, Ritalin)", "Non-stimulants", "Behavioral therapy", "Counseling", "Social skills training"],
        "prevention": ["Avoid toxins during pregnancy"],
        "when_to_see_doctor": "See a doctor if symptoms disrupt school, work, or relationships."
    }
}
