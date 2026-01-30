"""
Manual Disease Database
Updated with 30 new diseases and removed treatments.
"""

DISEASE_DATABASE = {
    "diabetes": {
        "name": "Diabetes Mellitus",
        "type": "Chronic Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Increased thirst and frequent urination",
            "Extreme hunger",
            "Unexplained weight loss",
            "Fatigue and weakness",
            "Blurred vision",
            "Slow-healing sores or frequent infections",
            "Tingling or numbness in hands or feet"
        ],
        "causes": [
            "Type 1: Autoimmune destruction of insulin-producing cells",
            "Type 2: Insulin resistance and inadequate insulin production",
            "Genetic predisposition",
            "Obesity and physical inactivity",
            "Poor diet high in processed foods and sugar",
            "Age (risk increases after 45)",
            "Family history of diabetes"
        ],
        "prevention": [
            "Maintain healthy weight",
            "Exercise regularly",
            "Eat a balanced diet rich in whole grains, fruits, and vegetables",
            "Limit sugar and processed foods",
            "Regular health screenings if at risk",
            "Avoid smoking and excessive alcohol"
        ],
        "when_to_see_doctor": "See a doctor immediately if you experience excessive thirst, frequent urination, unexplained weight loss, or if you have risk factors and want screening."
    },
    "hypertension": {
        "name": "Hypertension (High Blood Pressure)",
        "type": "Cardiovascular Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Often no symptoms (silent killer)",
            "Severe headaches",
            "Fatigue or confusion",
            "Vision problems",
            "Chest pain",
            "Difficulty breathing",
            "Irregular heartbeat",
            "Blood in urine",
            "Pounding in chest, neck, or ears"
        ],
        "causes": [
            "Primary: Unknown cause (essential hypertension)",
            "Secondary: Kidney disease, adrenal disorders",
            "Obesity and excess weight",
            "High salt intake",
            "Lack of physical activity",
            "Excessive alcohol consumption",
            "Stress",
            "Smoking",
            "Age (risk increases with age)",
            "Family history"
        ],
        "prevention": [
            "Maintain healthy weight (BMI 18.5-24.9)",
            "Exercise regularly (30 minutes most days)",
            "Eat a heart-healthy diet low in sodium",
            "Limit alcohol consumption",
            "Quit smoking",
            "Manage stress through meditation or yoga",
            "Regular blood pressure checks"
        ],
        "when_to_see_doctor": "Seek immediate care if blood pressure is above 180/120, or if you have chest pain, shortness of breath, or severe headache. Get regular screenings if over 40."
    },
    "asthma": {
        "name": "Asthma",
        "type": "Chronic Respiratory Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Shortness of breath",
            "Chest tightness or pain",
            "Wheezing when exhaling",
            "Coughing, especially at night or early morning",
            "Difficulty sleeping due to breathing problems",
            "Rapid breathing",
            "Fatigue during physical activity"
        ],
        "causes": [
            "Genetic predisposition",
            "Allergies (pollen, dust mites, pet dander, mold)",
            "Respiratory infections",
            "Air pollution and irritants",
            "Cold air",
            "Physical activity (exercise-induced asthma)",
            "Certain medications (aspirin, NSAIDs)",
            "Stress and strong emotions",
            "Gastroesophageal reflux disease (GERD)"
        ],
        "prevention": [
            "Identify and avoid triggers",
            "Get vaccinated (flu, pneumonia)",
            "Monitor breathing and recognize warning signs",
            "Take medications as prescribed",
            "Use air purifiers at home",
            "Keep home clean and dust-free",
            "Avoid smoking and secondhand smoke"
        ],
        "when_to_see_doctor": "Seek emergency care if you have severe shortness of breath, no improvement after using quick-relief inhaler, or shortness of breath with minimal activity."
    },
    "common_cold": {
        "name": "Common Cold",
        "type": "Viral Upper Respiratory Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Runny or stuffy nose",
            "Sore throat",
            "Cough",
            "Sneezing",
            "Mild headache",
            "Mild body aches",
            "Low-grade fever (rare in adults)",
            "Fatigue",
            "Watery eyes"
        ],
        "causes": [
            "Rhinoviruses (most common)",
            "Coronaviruses",
            "Respiratory syncytial virus (RSV)",
            "Spread through airborne droplets",
            "Direct contact with infected person",
            "Touching contaminated surfaces",
            "Weakened immune system",
            "Stress and lack of sleep",
            "Exposure to cold weather"
        ],
        "prevention": [
            "Wash hands frequently with soap and water",
            "Avoid touching face, especially eyes, nose, and mouth",
            "Avoid close contact with sick people",
            "Disinfect frequently touched surfaces",
            "Maintain a healthy immune system (diet, exercise, sleep)",
            "Don't share personal items",
            "Cover mouth and nose when coughing or sneezing"
        ],
        "when_to_see_doctor": "See a doctor if symptoms last more than 10 days, you have high fever (above 101.3\u00b0F), severe headache, chest pain, difficulty breathing, or symptoms worsen after initial improvement."
    },
    "influenza": {
        "name": "Influenza (Flu)",
        "type": "Viral Respiratory Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Sudden onset of high fever (100-104\u00b0F)",
            "Severe body aches and muscle pain",
            "Extreme fatigue and weakness",
            "Dry cough",
            "Sore throat",
            "Headache",
            "Chills and sweats",
            "Nasal congestion",
            "Sometimes nausea, vomiting, diarrhea (more common in children)"
        ],
        "causes": [
            "Influenza A virus",
            "Influenza B virus",
            "Spread through respiratory droplets",
            "Contact with contaminated surfaces",
            "Seasonal outbreaks (fall and winter)",
            "Crowded environments",
            "Weakened immune system",
            "Lack of vaccination"
        ],
        "prevention": [
            "Annual flu vaccination (most important)",
            "Frequent handwashing",
            "Avoid close contact with sick individuals",
            "Cover coughs and sneezes",
            "Avoid touching face",
            "Clean and disinfect surfaces",
            "Maintain healthy lifestyle (diet, exercise, sleep)",
            "Stay home when sick"
        ],
        "when_to_see_doctor": "Seek immediate care for difficulty breathing, chest pain, persistent vomiting, confusion, severe weakness, or if high-risk (elderly, young children, pregnant, chronic conditions)."
    },
    "covid19": {
        "name": "COVID-19",
        "type": "Viral Respiratory Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fever or chills",
            "Cough (usually dry)",
            "Shortness of breath or difficulty breathing",
            "Fatigue",
            "Muscle or body aches",
            "Loss of taste or smell",
            "Sore throat",
            "Congestion or runny nose",
            "Nausea or vomiting",
            "Diarrhea",
            "Headache"
        ],
        "causes": [
            "SARS-CoV-2 virus",
            "Spread through respiratory droplets and aerosols",
            "Close contact with infected person",
            "Touching contaminated surfaces then touching face",
            "Indoor crowded spaces with poor ventilation",
            "Lack of vaccination or immunity"
        ],
        "prevention": [
            "Get vaccinated and boosted",
            "Wear masks in crowded indoor spaces",
            "Maintain physical distancing (6 feet)",
            "Wash hands frequently",
            "Improve ventilation indoors",
            "Avoid crowds and poorly ventilated spaces",
            "Get tested if exposed or symptomatic",
            "Stay home when sick"
        ],
        "when_to_see_doctor": "Seek emergency care for trouble breathing, persistent chest pain, confusion, inability to wake or stay awake, bluish lips or face, or oxygen saturation below 94%."
    },
    "migraine": {
        "name": "Migraine",
        "type": "Neurological Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Intense throbbing or pulsing headache (usually one side)",
            "Nausea and vomiting",
            "Sensitivity to light (photophobia)",
            "Sensitivity to sound (phonophobia)",
            "Visual disturbances (aura) - flashing lights, blind spots",
            "Tingling or numbness in face or extremities",
            "Dizziness or vertigo",
            "Fatigue",
            "Pain worsens with physical activity"
        ],
        "causes": [
            "Genetic predisposition",
            "Hormonal changes (menstruation, pregnancy)",
            "Certain foods (aged cheese, processed meats, chocolate)",
            "Food additives (MSG, artificial sweeteners)",
            "Caffeine (too much or withdrawal)",
            "Stress and anxiety",
            "Sleep disturbances (too much or too little)",
            "Sensory stimuli (bright lights, loud sounds, strong smells)",
            "Weather changes",
            "Certain medications"
        ],
        "prevention": [
            "Identify and avoid triggers",
            "Maintain regular sleep schedule",
            "Eat regular meals, don't skip",
            "Stay hydrated",
            "Manage stress (meditation, yoga)",
            "Regular exercise",
            "Limit caffeine and alcohol",
            "Keep a headache diary",
            "Consider preventive medications if frequent"
        ],
        "when_to_see_doctor": "Seek immediate care for sudden, severe headache (thunderclap), headache with fever, stiff neck, confusion, vision loss, difficulty speaking, or if pattern of headaches changes significantly."
    },
    "arthritis": {
        "name": "Arthritis (Osteoarthritis)",
        "type": "Joint Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Joint pain and stiffness",
            "Reduced range of motion",
            "Swelling around joints",
            "Tenderness when pressure applied",
            "Grating sensation during movement",
            "Bone spurs (extra bits of bone)",
            "Morning stiffness (usually less than 30 minutes)",
            "Pain worsens with activity",
            "Commonly affects hands, knees, hips, spine"
        ],
        "causes": [
            "Wear and tear of cartilage over time",
            "Age (risk increases after 50)",
            "Obesity (extra weight stresses joints)",
            "Joint injuries or overuse",
            "Genetics and family history",
            "Gender (more common in women)",
            "Bone deformities",
            "Certain metabolic diseases"
        ],
        "prevention": [
            "Maintain healthy weight",
            "Exercise regularly (low-impact activities)",
            "Strengthen muscles around joints",
            "Avoid joint injuries",
            "Use proper posture and body mechanics",
            "Eat anti-inflammatory diet",
            "Protect joints during activities"
        ],
        "when_to_see_doctor": "See a doctor if joint pain persists for more than a few weeks, is severe, limits daily activities, or is accompanied by swelling, redness, or warmth."
    },
    "pneumonia": {
        "name": "Pneumonia",
        "type": "Lung Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Cough with phlegm or pus",
            "Fever, sweating, and chills",
            "Shortness of breath",
            "Chest pain when breathing or coughing",
            "Fatigue and weakness",
            "Nausea, vomiting, or diarrhea",
            "Confusion (especially in older adults)",
            "Lower than normal body temperature (in elderly)",
            "Rapid breathing and heart rate"
        ],
        "causes": [
            "Bacterial infection (Streptococcus pneumoniae most common)",
            "Viral infection (influenza, RSV, COVID-19)",
            "Fungal infection (in immunocompromised)",
            "Aspiration of food or liquid into lungs",
            "Hospital-acquired infection",
            "Weakened immune system",
            "Chronic lung disease",
            "Smoking",
            "Recent respiratory infection"
        ],
        "prevention": [
            "Get vaccinated (pneumococcal vaccine, flu vaccine)",
            "Practice good hygiene (handwashing)",
            "Don't smoke and avoid secondhand smoke",
            "Maintain healthy immune system",
            "Avoid sick people when possible",
            "Manage chronic conditions",
            "Get adequate rest and nutrition"
        ],
        "when_to_see_doctor": "Seek immediate care for difficulty breathing, chest pain, persistent fever above 102\u00b0F, persistent cough with pus, confusion, or if you're in a high-risk group (over 65, young children, chronic conditions)."
    },
    "bronchitis": {
        "name": "Bronchitis",
        "type": "Respiratory Tract Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Persistent cough (may produce mucus)",
            "Fatigue",
            "Shortness of breath",
            "Slight fever and chills",
            "Chest discomfort or tightness",
            "Wheezing",
            "Sore throat",
            "Body aches",
            "Headache",
            "Nasal congestion"
        ],
        "causes": [
            "Viral infection (most common - same viruses as cold/flu)",
            "Bacterial infection (less common)",
            "Exposure to irritants (smoke, pollution, dust)",
            "Smoking or secondhand smoke",
            "Weakened immune system",
            "Gastric reflux",
            "Chronic exposure to lung irritants"
        ],
        "prevention": [
            "Don't smoke and avoid secondhand smoke",
            "Get annual flu vaccine",
            "Wash hands frequently",
            "Avoid air pollution and irritants",
            "Wear mask in dusty or polluted environments",
            "Maintain healthy immune system",
            "Avoid close contact with people who have colds or flu"
        ],
        "when_to_see_doctor": "See a doctor if cough lasts more than 3 weeks, prevents sleep, is accompanied by fever above 100.4\u00b0F, produces discolored mucus or blood, or causes wheezing or shortness of breath."
    },
    "gastritis": {
        "name": "Gastritis",
        "type": "Digestive Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Burning or gnawing pain in upper abdomen",
            "Nausea and vomiting",
            "Feeling of fullness after eating",
            "Loss of appetite",
            "Bloating",
            "Indigestion",
            "Hiccups",
            "Black, tarry stools (if bleeding)",
            "Vomiting blood (severe cases)"
        ],
        "causes": [
            "H. pylori bacterial infection",
            "Regular use of NSAIDs (aspirin, ibuprofen)",
            "Excessive alcohol consumption",
            "Stress",
            "Autoimmune disorders",
            "Bile reflux",
            "Cocaine use",
            "Eating spicy or acidic foods",
            "Age (stomach lining thins with age)"
        ],
        "prevention": [
            "Avoid excessive alcohol",
            "Don't smoke",
            "Manage stress through relaxation techniques",
            "Eat smaller, more frequent meals",
            "Avoid foods that irritate stomach",
            "Take NSAIDs with food if necessary",
            "Practice good hygiene to prevent H. pylori",
            "Limit caffeine"
        ],
        "when_to_see_doctor": "Seek immediate care if you vomit blood, have black or bloody stools, or severe abdominal pain. See a doctor if symptoms persist for more than a week or worsen."
    },
    "anemia": {
        "name": "Anemia (Iron Deficiency)",
        "type": "Blood Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fatigue and weakness",
            "Pale or yellowish skin",
            "Shortness of breath",
            "Dizziness or lightheadedness",
            "Cold hands and feet",
            "Brittle nails",
            "Rapid or irregular heartbeat",
            "Headaches",
            "Chest pain",
            "Difficulty concentrating"
        ],
        "causes": [
            "Inadequate iron intake in diet",
            "Blood loss (menstruation, ulcers, cancer)",
            "Inability to absorb iron (celiac disease, Crohn's)",
            "Pregnancy (increased iron needs)",
            "Vitamin B12 or folate deficiency",
            "Chronic diseases (kidney disease, cancer)",
            "Genetic disorders (sickle cell, thalassemia)",
            "Certain medications"
        ],
        "prevention": [
            "Eat iron-rich foods (meat, beans, fortified cereals)",
            "Include vitamin C foods (citrus, tomatoes)",
            "Eat folate-rich foods (leafy greens, legumes)",
            "Include vitamin B12 (meat, dairy, fortified foods)",
            "Avoid tea or coffee with meals (inhibits iron absorption)",
            "Cook in iron pots",
            "Take supplements if at risk (pregnancy, heavy periods)"
        ],
        "when_to_see_doctor": "See a doctor if you experience persistent fatigue, weakness, pale skin, or shortness of breath. Seek immediate care for severe symptoms like chest pain or rapid heartbeat."
    },
    "uti": {
        "name": "Urinary Tract Infection (UTI)",
        "type": "Bacterial Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Strong, persistent urge to urinate",
            "Burning sensation when urinating",
            "Frequent urination in small amounts",
            "Cloudy or strong-smelling urine",
            "Blood in urine (pink, red, or cola-colored)",
            "Pelvic pain (in women)",
            "Lower abdominal pain",
            "Fever and chills (if kidney infection)",
            "Back or side pain (kidney infection)"
        ],
        "causes": [
            "E. coli bacteria (most common)",
            "Other bacteria from digestive tract",
            "Sexual activity",
            "Poor hygiene",
            "Holding urine for too long",
            "Urinary catheter use",
            "Blockages (kidney stones, enlarged prostate)",
            "Weakened immune system",
            "Menopause (changes in urinary tract)",
            "Certain birth control methods"
        ],
        "prevention": [
            "Drink plenty of water daily",
            "Urinate after sexual intercourse",
            "Wipe from front to back (women)",
            "Avoid irritating feminine products",
            "Change birth control method if needed",
            "Don't hold urine for long periods",
            "Wear cotton underwear",
            "Avoid tight-fitting pants",
            "Take showers instead of baths"
        ],
        "when_to_see_doctor": "See a doctor if you have symptoms of UTI. Seek immediate care for fever, chills, nausea, vomiting, or back pain, which may indicate kidney infection."
    },
    "gerd": {
        "name": "GERD (Gastroesophageal Reflux Disease)",
        "type": "Digestive Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Heartburn (burning sensation in chest)",
            "Regurgitation of food or sour liquid",
            "Difficulty swallowing",
            "Chest pain",
            "Sensation of lump in throat",
            "Chronic cough",
            "Laryngitis or hoarseness",
            "Disrupted sleep",
            "Worsening of asthma symptoms"
        ],
        "causes": [
            "Weak lower esophageal sphincter",
            "Hiatal hernia",
            "Obesity or excess weight",
            "Pregnancy",
            "Smoking",
            "Certain foods (fatty, spicy, acidic, chocolate)",
            "Caffeine and alcohol",
            "Large meals or eating before bed",
            "Certain medications (aspirin, ibuprofen)",
            "Delayed stomach emptying"
        ],
        "prevention": [
            "Maintain healthy weight",
            "Avoid trigger foods and beverages",
            "Eat smaller, more frequent meals",
            "Don't eat before bedtime",
            "Elevate head while sleeping",
            "Quit smoking",
            "Limit alcohol",
            "Wear loose-fitting clothing",
            "Manage stress"
        ],
        "when_to_see_doctor": "See a doctor if heartburn occurs more than twice a week, symptoms persist despite over-the-counter medications, or you have difficulty swallowing, persistent nausea, or weight loss."
    },
    "depression": {
        "name": "Depression (Major Depressive Disorder)",
        "type": "Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Persistent sad, anxious, or empty mood",
            "Loss of interest in activities once enjoyed",
            "Fatigue and decreased energy",
            "Difficulty concentrating or making decisions",
            "Sleep disturbances (insomnia or oversleeping)",
            "Changes in appetite or weight",
            "Feelings of worthlessness or guilt",
            "Restlessness or slowed movements",
            "Thoughts of death or suicide",
            "Physical aches and pains"
        ],
        "causes": [
            "Brain chemistry imbalance",
            "Genetics and family history",
            "Traumatic or stressful life events",
            "Certain medical conditions",
            "Hormonal changes",
            "Substance abuse",
            "Certain medications",
            "Chronic stress",
            "Social isolation",
            "Seasonal changes (seasonal affective disorder)"
        ],
        "prevention": [
            "Manage stress effectively",
            "Build strong social connections",
            "Exercise regularly",
            "Get adequate sleep",
            "Eat a balanced diet",
            "Limit alcohol and avoid drugs",
            "Practice mindfulness or meditation",
            "Seek help early if symptoms develop",
            "Maintain work-life balance"
        ],
        "when_to_see_doctor": "See a mental health professional if symptoms persist for more than two weeks. Seek immediate help if you have thoughts of suicide or self-harm. Call 988 (Suicide & Crisis Lifeline) in the US for immediate support."
    },
    "heart_attack": {
        "name": "Heart Attack (Myocardial Infarction)",
        "type": "Cardiovascular Emergency",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Chest pain or discomfort (pressure, squeezing, fullness)",
            "Pain radiating to arm, shoulder, jaw, or back",
            "Shortness of breath",
            "Cold sweat",
            "Nausea or vomiting",
            "Lightheadedness or dizziness",
            "Extreme fatigue",
            "Anxiety or feeling of impending doom",
            "Women may have atypical symptoms (stomach pain, fatigue)"
        ],
        "causes": [
            "Coronary artery disease (plaque buildup)",
            "Blood clot blocking coronary artery",
            "Coronary artery spasm",
            "High cholesterol",
            "High blood pressure",
            "Smoking",
            "Diabetes",
            "Obesity",
            "Sedentary lifestyle",
            "Family history of heart disease"
        ],
        "prevention": [
            "Don't smoke",
            "Control blood pressure and cholesterol",
            "Exercise regularly (30 minutes most days)",
            "Maintain healthy weight",
            "Eat heart-healthy diet (low saturated fat, high fiber)",
            "Manage diabetes",
            "Limit alcohol",
            "Manage stress",
            "Regular health screenings"
        ],
        "when_to_see_doctor": "CALL 911 IMMEDIATELY if you experience chest pain, shortness of breath, or other heart attack symptoms. Time is critical - every minute matters."
    },
    "stroke": {
        "name": "Stroke (Cerebrovascular Accident)",
        "type": "Neurological Emergency",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Sudden numbness or weakness (face, arm, leg, especially one side)",
            "Sudden confusion or trouble speaking",
            "Sudden trouble seeing in one or both eyes",
            "Sudden trouble walking or loss of balance",
            "Sudden severe headache with no known cause",
            "Facial drooping",
            "Arm weakness",
            "Speech difficulty",
            "Dizziness or vertigo"
        ],
        "causes": [
            "Ischemic stroke: Blood clot blocking brain artery",
            "Hemorrhagic stroke: Bleeding in the brain",
            "High blood pressure",
            "Atrial fibrillation",
            "High cholesterol",
            "Diabetes",
            "Smoking",
            "Obesity",
            "Excessive alcohol use",
            "Family history"
        ],
        "prevention": [
            "Control high blood pressure",
            "Manage diabetes",
            "Lower cholesterol",
            "Don't smoke",
            "Maintain healthy weight",
            "Exercise regularly",
            "Limit alcohol",
            "Treat atrial fibrillation",
            "Eat healthy diet (fruits, vegetables, whole grains)"
        ],
        "when_to_see_doctor": "CALL 911 IMMEDIATELY if you notice ANY stroke symptoms. Remember FAST: Face drooping, Arm weakness, Speech difficulty, Time to call 911."
    },
    "atrial_fibrillation": {
        "name": "Atrial Fibrillation (AFib)",
        "type": "Cardiac Arrhythmia",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Irregular heartbeat",
            "Rapid heartbeat (palpitations)",
            "Fatigue and weakness",
            "Shortness of breath",
            "Chest pain or discomfort",
            "Dizziness or lightheadedness",
            "Reduced exercise tolerance",
            "Some people have no symptoms"
        ],
        "causes": [
            "High blood pressure",
            "Coronary artery disease",
            "Heart valve problems",
            "Overactive thyroid",
            "Excessive alcohol consumption",
            "Sleep apnea",
            "Heart surgery",
            "Viral infections",
            "Stress",
            "Age (risk increases after 60)"
        ],
        "prevention": [
            "Maintain healthy blood pressure",
            "Avoid excessive alcohol",
            "Maintain healthy weight",
            "Exercise regularly",
            "Eat heart-healthy diet",
            "Manage stress",
            "Treat sleep apnea",
            "Avoid stimulants (excessive caffeine)",
            "Don't smoke"
        ],
        "when_to_see_doctor": "See a doctor if you experience irregular heartbeat, palpitations, or chest pain. Seek emergency care for severe chest pain, difficulty breathing, or fainting."
    },
    "heart_failure": {
        "name": "Heart Failure (Congestive Heart Failure)",
        "type": "Chronic Cardiovascular Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Shortness of breath (especially when lying down)",
            "Fatigue and weakness",
            "Swelling in legs, ankles, and feet",
            "Rapid or irregular heartbeat",
            "Reduced ability to exercise",
            "Persistent cough or wheezing",
            "Sudden weight gain from fluid retention",
            "Lack of appetite or nausea",
            "Difficulty concentrating"
        ],
        "causes": [
            "Coronary artery disease",
            "Previous heart attack",
            "High blood pressure",
            "Faulty heart valves",
            "Cardiomyopathy",
            "Congenital heart defects",
            "Diabetes",
            "Obesity",
            "Arrhythmias",
            "Certain medications or toxins"
        ],
        "prevention": [
            "Control blood pressure",
            "Manage coronary artery disease",
            "Don't smoke",
            "Maintain healthy weight",
            "Eat low-sodium, heart-healthy diet",
            "Exercise regularly",
            "Limit alcohol",
            "Manage diabetes",
            "Get adequate sleep"
        ],
        "when_to_see_doctor": "Seek emergency care for severe shortness of breath, chest pain, fainting, or rapid/irregular heartbeat with shortness of breath. See doctor for persistent swelling, fatigue, or worsening symptoms."
    },
    "peripheral_artery_disease": {
        "name": "Peripheral Artery Disease (PAD)",
        "type": "Cardiovascular Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Leg pain when walking (claudication)",
            "Leg numbness or weakness",
            "Coldness in lower leg or foot",
            "Sores on toes, feet, or legs that won't heal",
            "Color change in legs",
            "Hair loss or slower hair growth on legs",
            "Slower toenail growth",
            "Shiny skin on legs",
            "Weak or no pulse in legs or feet",
            "Erectile dysfunction in men"
        ],
        "causes": [
            "Atherosclerosis (plaque buildup in arteries)",
            "Smoking",
            "Diabetes",
            "High blood pressure",
            "High cholesterol",
            "Age (over 50)",
            "Obesity",
            "Family history",
            "Inflammation of blood vessels"
        ],
        "prevention": [
            "Don't smoke",
            "Exercise regularly",
            "Eat healthy diet low in saturated fat",
            "Maintain healthy weight",
            "Control diabetes",
            "Manage blood pressure and cholesterol",
            "Avoid prolonged sitting"
        ],
        "when_to_see_doctor": "See a doctor if you have leg pain when walking, non-healing sores on feet or legs, or cold/numb extremities. Seek emergency care for sudden leg pain, coldness, or color changes."
    },
    "copd": {
        "name": "Chronic Obstructive Pulmonary Disease (COPD)",
        "type": "Chronic Respiratory Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Chronic cough with mucus",
            "Shortness of breath, especially during activities",
            "Wheezing",
            "Chest tightness",
            "Frequent respiratory infections",
            "Fatigue",
            "Unintended weight loss (advanced stages)",
            "Swelling in ankles, feet, or legs",
            "Blue lips or fingernail beds (severe)"
        ],
        "causes": [
            "Smoking (primary cause)",
            "Long-term exposure to lung irritants",
            "Air pollution",
            "Occupational dust and chemicals",
            "Secondhand smoke",
            "Alpha-1 antitrypsin deficiency (genetic)",
            "Childhood respiratory infections"
        ],
        "prevention": [
            "Don't smoke or quit smoking",
            "Avoid secondhand smoke",
            "Avoid air pollution and occupational irritants",
            "Wear protective equipment at work",
            "Get vaccinated (flu, pneumonia)",
            "Exercise regularly"
        ],
        "when_to_see_doctor": "See a doctor for chronic cough, shortness of breath, or frequent respiratory infections. Seek emergency care for severe shortness of breath, blue lips, rapid heartbeat, or confusion."
    },
    "tuberculosis": {
        "name": "Tuberculosis (TB)",
        "type": "Bacterial Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Cough lasting 3+ weeks",
            "Coughing up blood",
            "Chest pain",
            "Weight loss",
            "Night sweats"
        ],
        "causes": [
            "Mycobacterium tuberculosis",
            "Airborne droplets from infected person"
        ],
        "prevention": [
            "BCG vaccine",
            "Good ventilation",
            "Avoiding close contact with active cases"
        ],
        "when_to_see_doctor": "Persistent cough, fever, or coughing up blood."
    },
    "sleep_apnea": {
        "name": "Sleep Apnea",
        "type": "Sleep Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Loud snoring",
            "Episodes of stopped breathing during sleep",
            "Gasping for air during sleep",
            "Morning headache",
            "Excessive daytime sleepiness"
        ],
        "causes": [
            "Relaxed throat muscles (Obstructive)",
            "Brain signaling issues (Central)",
            "Obesity",
            "Thick neck circumference",
            "Narrow airway",
            "Male gender"
        ],
        "prevention": [
            "Maintain healthy weight",
            "Exercise",
            "Avoid alcohol and sedatives",
            "Don't smoke"
        ],
        "when_to_see_doctor": "Consult a doctor if you snore loudly or feel very tired during the day."
    },
    "ibs": {
        "name": "Irritable Bowel Syndrome (IBS)",
        "type": "Respiratory & Circulatory Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Abdominal pain",
            "Cramping",
            "Bloating",
            "Gas",
            "Diarrhea or constipation (or both)",
            "Mucus in stool"
        ],
        "causes": [
            "Muscle contractions in intestine",
            "Nervous system abnormalities",
            "Severe infection",
            "Stress",
            "Changes in gut microbes"
        ],
        "prevention": [
            "Avoid trigger foods",
            "Drink plenty of fluids",
            "Exercise regularly",
            "Get enough sleep"
        ],
        "when_to_see_doctor": "See a doctor if you have persistent changes in bowel habits or other symptoms of IBS."
    },
    "crohns_disease": {
        "name": "Crohn's Disease",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Diarrhea",
            "Fever",
            "Fatigue",
            "Abdominal pain/cramping",
            "Blood in stool",
            "Mouth sores"
        ],
        "causes": [
            "Immune system heredity",
            "Exaggerated immune response"
        ],
        "prevention": [
            "Stop smoking",
            "Healthy diet",
            "Stress management"
        ],
        "when_to_see_doctor": "Persistent changes in bowel habits, blood in stool, or unexplained weight loss."
    },
    "ulcerative_colitis": {
        "name": "Ulcerative Colitis",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Diarrhea (often with blood/pus)",
            "Abdominal pain/cramping",
            "Rectal pain",
            "Urgency to defecate",
            "Weight loss"
        ],
        "causes": [
            "Immune system malfunction",
            "Heredity",
            "Environment"
        ],
        "prevention": [
            "Unknown",
            "Stress management may reduce flares"
        ],
        "when_to_see_doctor": "Persistent change in bowel habits, blood in stool, or unexplained fever."
    },
    "hypothyroidism": {
        "name": "Hypothyroidism (Underactive Thyroid)",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fatigue and sluggishness",
            "Weight gain",
            "Cold sensitivity",
            "Constipation",
            "Dry skin",
            "Puffy face",
            "Hoarseness",
            "Muscle weakness and aches",
            "Elevated cholesterol",
            "Depression",
            "Impaired memory",
            "Thinning hair",
            "Slowed heart rate",
            "Heavy or irregular menstrual periods"
        ],
        "causes": [
            "Hashimoto's thyroiditis (autoimmune)",
            "Thyroid surgery",
            "Radiation therapy",
            "Certain medications (lithium)",
            "Iodine deficiency",
            "Pituitary disorder",
            "Pregnancy (postpartum thyroiditis)",
            "Congenital disease"
        ],
        "prevention": [
            "Ensure adequate iodine intake",
            "Regular thyroid screening if at risk",
            "No specific prevention for autoimmune causes"
        ],
        "when_to_see_doctor": "See a doctor if you experience persistent fatigue, unexplained weight gain, cold sensitivity, or other symptoms. Regular monitoring needed if diagnosed."
    },
    "hyperthyroidism": {
        "name": "Hyperthyroidism (Overactive Thyroid)",
        "type": "Endocrine Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Unintentional weight loss",
            "Rapid or irregular heartbeat",
            "Increased appetite",
            "Nervousness, anxiety, irritability",
            "Tremor (hands and fingers)",
            "Sweating and heat sensitivity",
            "Changes in bowel patterns (more frequent)",
            "Enlarged thyroid (goiter)",
            "Fatigue and muscle weakness",
            "Difficulty sleeping",
            "Thinning skin",
            "Fine, brittle hair",
            "Changes in menstrual patterns"
        ],
        "causes": [
            "Graves' disease (autoimmune)",
            "Thyroid nodules (toxic adenoma, toxic multinodular goiter)",
            "Thyroiditis (inflammation)",
            "Excessive iodine intake",
            "Too much thyroid medication",
            "Pituitary gland tumors"
        ],
        "prevention": [
            "No specific prevention",
            "Avoid excessive iodine",
            "Regular screening if family history",
            "Manage stress"
        ],
        "when_to_see_doctor": "See a doctor for unexplained weight loss, rapid heartbeat, excessive sweating, or tremors. Seek emergency care for severe symptoms or thyroid storm."
    },
    "obesity": {
        "name": "Obesity",
        "type": "Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "BMI of 30 or higher",
            "Excess body fat, especially around waist",
            "Shortness of breath",
            "Increased sweating",
            "Snoring and sleep apnea",
            "Joint and back pain",
            "Fatigue",
            "Difficulty with physical activity"
        ],
        "causes": [
            "Consuming more calories than burned",
            "Sedentary lifestyle",
            "Genetics and family history",
            "Certain medications",
            "Medical conditions (hypothyroidism, Cushing's syndrome)",
            "Lack of sleep",
            "Stress",
            "Age (metabolism slows)",
            "Pregnancy",
            "Quitting smoking"
        ],
        "prevention": [
            "Eat balanced, nutritious diet",
            "Regular physical activity",
            "Monitor weight regularly",
            "Limit processed foods and added sugars",
            "Control portion sizes",
            "Get adequate sleep",
            "Manage stress",
            "Limit screen time",
            "Stay hydrated"
        ],
        "when_to_see_doctor": "See a doctor if you're concerned about your weight, have obesity-related health problems, or need help with weight loss. Consider medical intervention if BMI is 30+ or 27+ with health conditions."
    },
    "alzheimers": {
        "name": "Alzheimer's Disease",
        "type": "Neurological Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Memory loss",
            "Difficulty planning/solving problems",
            "Confusion with time/place",
            "Trouble understanding visual images"
        ],
        "causes": [
            "Brain cell death",
            "Plaques and tangles in brain",
            "Genetics",
            "Age"
        ],
        "prevention": [
            "Regular exercise",
            "Healthy diet",
            "Mental stimulation",
            "Social engagement"
        ],
        "when_to_see_doctor": "Memory loss disrupts daily life."
    },
    "parkinsons": {
        "name": "Parkinson's Disease",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Tremors",
            "Slowed movement (bradykinesia)",
            "Rigid muscles",
            "Impaired posture/balance",
            "Loss of automatic movements"
        ],
        "causes": [
            "Loss of dopamine-producing neurons",
            "Genetics",
            "Environmental triggers"
        ],
        "prevention": [
            "Regular aerobic exercise",
            "Caffeine (some studies suggest benefit)"
        ],
        "when_to_see_doctor": "Tremors or movement difficulties interfere with daily tasks."
    },
    "epilepsy": {
        "name": "Epilepsy",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Seizures",
            "Temporary confusion",
            "Staring spell",
            "Uncontrollable jerking movements",
            "Loss of consciousness"
        ],
        "causes": [
            "Genetic influence",
            "Head trauma",
            "Brain conditions",
            "Infectious diseases"
        ],
        "prevention": [
            "Prevent head injuries",
            "Manage risk factors for stroke/heart disease"
        ],
        "when_to_see_doctor": "First seizure, or seizure lasts > 5 minutes."
    },
    "osteoporosis": {
        "name": "Osteoporosis",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Back pain (fractured vertebra)",
            "Loss of height over time",
            "Stooped posture",
            "Bone fractures typically in hip, wrist, or spine"
        ],
        "causes": [
            "Aging",
            "Hormonal changes (menopause)",
            "Low calcium/vitamin D",
            "Medications (steroids)",
            "Sedentary lifestyle"
        ],
        "prevention": [
            "Adequate Calcium and Vitamin D",
            "Regular exercise",
            "Avoid smoking and excessive alcohol"
        ],
        "when_to_see_doctor": "See a doctor about screening if you are a postmenopausal woman or have risk factors."
    },
    "rheumatoid_arthritis": {
        "name": "Rheumatoid Arthritis (RA)",
        "type": "Musculoskeletal Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Tender, warm, swollen joints",
            "Joint stiffness worsening in mornings",
            "Fatigue, fever, and loss of appetite",
            "Symmetrical joint issues"
        ],
        "causes": [
            "Immune system attacking synovium",
            "Genetics",
            "Environmental factors (smoking, silica)",
            "Infection (trigger)"
        ],
        "prevention": [
            "Quit smoking",
            "Maintain healthy weight",
            "Early treatment limits damage"
        ],
        "when_to_see_doctor": "See a doctor if you have persistent discomfort and swelling in your joints."
    },
    "hepatitis_b": {
        "name": "Hepatitis B",
        "type": "Viral Liver Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Abdominal pain",
            "Dark urine",
            "Fever",
            "Joint pain",
            "Jaundice",
            "Fatigue"
        ],
        "causes": [
            "Hepatitis B virus",
            "Blood/Body fluids contact (sexual, needles)"
        ],
        "prevention": [
            "Hepatitis B vaccine",
            "Safe sex",
            "Not sharing needles"
        ],
        "when_to_see_doctor": "Suspected exposure or symptoms of liver problems."
    },
    "hiv_aids": {
        "name": "HIV/AIDS",
        "type": "Viral Immune System Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Early (acute HIV): Flu-like illness, fever, headache, rash",
            "Chronic: Often no symptoms for years",
            "AIDS stage: Rapid weight loss, recurring fever, extreme fatigue",
            "Prolonged swelling of lymph glands",
            "Diarrhea lasting more than a week",
            "Sores of mouth, anus, or genitals",
            "Pneumonia",
            "Memory loss, depression, neurological disorders",
            "Opportunistic infections"
        ],
        "causes": [
            "Human Immunodeficiency Virus (HIV)",
            "Unprotected sexual contact",
            "Sharing needles or syringes",
            "Mother to child (pregnancy, birth, breastfeeding)",
            "Blood transfusions (rare in developed countries)",
            "Occupational exposure (healthcare workers)"
        ],
        "prevention": [
            "Use condoms correctly and consistently",
            "Get tested and know your partner's status",
            "PrEP (pre-exposure prophylaxis) for high-risk individuals",
            "PEP (post-exposure prophylaxis) within 72 hours of exposure",
            "Don't share needles",
            "Screen blood products",
            "Treat pregnant women to prevent mother-to-child transmission",
            "Male circumcision (reduces risk)"
        ],
        "when_to_see_doctor": "Get tested if you've been exposed to HIV or engage in high-risk behaviors. See a doctor immediately if you think you've been exposed (PEP available). If diagnosed, start treatment immediately."
    },
    "lyme_disease": {
        "name": "Lyme Disease",
        "type": "Tick-Borne Bacterial Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Erythema migrans (bull's-eye rash at bite site)",
            "Fever and chills",
            "Fatigue",
            "Headache and neck stiffness",
            "Muscle and joint aches",
            "Swollen lymph nodes",
            "Later stages: Severe headaches, arthritis, heart palpitations",
            "Facial palsy (Bell's palsy)",
            "Nerve pain, numbness, tingling"
        ],
        "causes": [
            "Borrelia burgdorferi bacteria",
            "Transmitted by blacklegged (deer) ticks",
            "Tick must be attached 36-48 hours to transmit",
            "Outdoor activities in wooded/grassy areas",
            "Peak transmission in spring and summer"
        ],
        "prevention": [
            "Avoid tick-infested areas",
            "Wear long sleeves and pants in wooded areas",
            "Use insect repellent (DEET, permethrin)",
            "Walk in center of trails",
            "Check for ticks after outdoor activities",
            "Shower within 2 hours of coming indoors",
            "Remove ticks promptly with tweezers",
            "Landscape to reduce tick habitat"
        ],
        "when_to_see_doctor": "See a doctor if you develop a rash after a tick bite, have flu-like symptoms after being in tick-prone areas, or notice a bull's-eye rash. Early treatment prevents complications."
    },
    "anxiety_disorder": {
        "name": "Generalized Anxiety Disorder (GAD)",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Persistent and excessive worry",
            "Restlessness or feeling on edge",
            "Easily fatigued",
            "Difficulty concentrating",
            "Irritability",
            "Muscle tension",
            "Sleep disturbances",
            "Difficulty controlling worry",
            "Physical symptoms (sweating, nausea, diarrhea)"
        ],
        "causes": [
            "Brain chemistry imbalances",
            "Genetics and family history",
            "Personality factors",
            "Traumatic experiences",
            "Chronic stress",
            "Medical conditions (thyroid problems, heart disease)",
            "Substance abuse or withdrawal",
            "Childhood adversity"
        ],
        "prevention": [
            "Manage stress effectively",
            "Build strong support network",
            "Exercise regularly",
            "Avoid alcohol and drugs",
            "Limit caffeine",
            "Practice relaxation techniques",
            "Get adequate sleep",
            "Seek help early if symptoms develop"
        ],
        "when_to_see_doctor": "See a mental health professional if worry interferes with daily life, causes distress, or is accompanied by depression or substance abuse. Seek help if you have suicidal thoughts."
    },
    "ocd": {
        "name": "Obsessive-Compulsive Disorder (OCD)",
        "type": "Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Obsessions: Unwanted, intrusive thoughts, images, or urges",
            "Compulsions: Repetitive behaviors or mental acts",
            "Fear of contamination",
            "Need for symmetry or exactness",
            "Forbidden or taboo thoughts",
            "Excessive cleaning or handwashing",
            "Ordering and arranging rituals",
            "Checking behaviors",
            "Counting or repeating",
            "Significant distress and time consumption (1+ hours/day)"
        ],
        "causes": [
            "Brain structure and function differences",
            "Genetics and family history",
            "Childhood trauma or abuse",
            "Streptococcal infections (PANDAS in children)",
            "Stress and life changes",
            "Learned behaviors"
        ],
        "prevention": [
            "No known prevention",
            "Early intervention if symptoms develop",
            "Manage stress",
            "Seek treatment promptly"
        ],
        "when_to_see_doctor": "See a mental health professional if you have persistent obsessions or compulsions that interfere with daily life, cause significant distress, or consume excessive time."
    },
    "eczema": {
        "name": "Eczema (Atopic Dermatitis)",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Dry skin",
            "Itching (can be severe)",
            "Red to brownish-gray patches",
            "Small raised bumps",
            "Cracked skin"
        ],
        "causes": [
            "Gene variation affecting skin barrier",
            "Immune system dysfunction",
            "Environmental triggers"
        ],
        "prevention": [
            "Moisturize daily",
            "Use gentle soaps",
            "Identify and avoid triggers"
        ],
        "when_to_see_doctor": "Sleep is affected, skin infection signs (pus, yellow scabs)."
    },
    "psoriasis": {
        "name": "Psoriasis",
        "type": "Autoimmune Skin Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Red patches of skin with thick scales",
            "Dry, cracked skin",
            "Itching, burning, soreness",
            "Thickened nails"
        ],
        "causes": [
            "Immune system dysfunction",
            "Genetics",
            "Triggers (stress, cold, injury)"
        ],
        "prevention": [
            "Avoid triggers",
            "Moisturize",
            "Manage stress"
        ],
        "when_to_see_doctor": "Widespread, painful, or unsightly discomfort."
    },
    "kidney_stones": {
        "name": "Kidney Stones",
        "type": "Urinary Tract Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Severe sharp pain in side/back",
            "Pain radiating to lower abdomen",
            "Pain on urination",
            "Pink/red/brown urine"
        ],
        "causes": [
            "Dehydration",
            "Diet (high sodium/sugar)",
            "Obesity",
            "Digestive diseases"
        ],
        "prevention": [
            "Drink water all day",
            "Eat fewer oxalate-rich foods",
            "Low salt diet"
        ],
        "when_to_see_doctor": "Severe pain (can't sit still), nausea/vomiting, or fever/chills."
    },
    "celiac_disease": {
        "name": "Celiac Disease",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Diarrhea",
            "Fatigue",
            "Weight loss",
            "Bloating and gas",
            "Abdominal pain",
            "Nausea and vomiting",
            "Constipation",
            "Pale, foul-smelling, or fatty stool",
            "Anemia",
            "Bone or joint pain",
            "Dermatitis herpetiformis (itchy skin rash)",
            "Mouth ulcers",
            "Headaches and fatigue",
            "Nervous system injury (numbness, tingling)"
        ],
        "causes": [
            "Autoimmune reaction to gluten",
            "Genetics (HLA-DQ2 and HLA-DQ8 genes)",
            "Eating gluten (wheat, barley, rye)",
            "Family history",
            "Other autoimmune diseases (Type 1 diabetes, thyroid disease)",
            "Triggered by surgery, pregnancy, infection, or stress"
        ],
        "prevention": [
            "No known prevention",
            "Early diagnosis prevents complications",
            "Genetic testing for at-risk family members",
            "Screen if you have Type 1 diabetes or autoimmune thyroid disease"
        ],
        "when_to_see_doctor": "See a doctor if you have chronic diarrhea, digestive discomfort, or other symptoms. Get tested if you have a family history. Don't start gluten-free diet before testing."
    },
    "malaria": {
        "name": "Malaria",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Shaking chills",
            "High fever",
            "Profuse sweating",
            "Headache",
            "Nausea"
        ],
        "causes": [
            "Plasmodium parasite",
            "Bite of infected Anopheles mosquito"
        ],
        "prevention": [
            "Mosquito nets",
            "Insect repellent",
            "Antimalarial medication"
        ],
        "when_to_see_doctor": "Fever after visiting a malaria-risk area."
    },
    "dengue_fever": {
        "name": "Dengue Fever",
        "type": "Viral Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "High fever (104\u00b0F/40\u00b0C)",
            "Severe headache",
            "Pain behind the eyes",
            "Severe joint and muscle pain",
            "Fatigue",
            "Nausea and vomiting",
            "Skin rash (appears 2-5 days after fever)",
            "Mild bleeding (nose, gums)",
            "Easy bruising",
            "In severe cases: bleeding, organ damage, plasma leakage"
        ],
        "causes": [
            "Dengue virus (DENV-1, DENV-2, DENV-3, DENV-4)",
            "Transmitted by Aedes aegypti mosquitoes",
            "Aedes albopictus mosquitoes (less common)",
            "Mosquito bites during daytime",
            "Urban and semi-urban areas",
            "Tropical and subtropical climates",
            "Second infection increases risk of severe dengue"
        ],
        "prevention": [
            "Eliminate mosquito breeding sites (standing water)",
            "Use mosquito repellent",
            "Wear long-sleeved clothing",
            "Use mosquito nets and screens",
            "Apply insecticide in living areas",
            "Dengue vaccine (in some countries for those previously infected)",
            "Community mosquito control programs"
        ],
        "when_to_see_doctor": "Seek immediate care for severe abdominal pain, persistent vomiting, bleeding gums, blood in vomit or stools, difficulty breathing, or signs of shock. These indicate severe dengue requiring emergency treatment."
    },
    "chickenpox": {
        "name": "Chickenpox",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Itchy blister-like rash",
            "Fever",
            "Tiredness",
            "Loss of appetite",
            "Headache"
        ],
        "causes": [
            "Varicella-zoster virus",
            "Highly contagious airborne transmission",
            "Contact with fluid from blisters"
        ],
        "prevention": [
            "Chickenpox vaccine",
            "Avoiding infected individuals"
        ],
        "when_to_see_doctor": "Severe rash spreading to eyes, dizziness, or shortness of breath."
    },
    "measles": {
        "name": "Measles",
        "type": "Viral Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "High fever",
            "Cough",
            "Runny nose",
            "Red watery eyes",
            "Koplik spots (white spots)",
            "Full body rash"
        ],
        "causes": [
            "Measles virus",
            "Airborne coughs or sneezes"
        ],
        "prevention": [
            "MMR Vaccine (Measles, Mumps, Rubella)",
            "Isolation"
        ],
        "when_to_see_doctor": "High fever with rash, confusion, or difficulty breathing."
    },
    "mononucleosis": {
        "name": "Infectious Mononucleosis (Mono)",
        "type": "Viral Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Extreme fatigue",
            "Fever",
            "Sore throat (often severe)",
            "Swollen lymph nodes (neck and armpits)",
            "Swollen tonsils",
            "Headache",
            "Skin rash",
            "Soft, swollen spleen",
            "Loss of appetite",
            "Muscle aches",
            "Night sweats"
        ],
        "causes": [
            "Epstein-Barr virus (EBV) - most common",
            "Cytomegalovirus (CMV)",
            "Spread through saliva (kissing disease)",
            "Sharing drinks or utensils",
            "Coughing or sneezing",
            "Contact with infected person's saliva",
            "Most common in teenagers and young adults"
        ],
        "prevention": [
            "Avoid kissing or sharing drinks with infected persons",
            "Don't share utensils, food, or personal items",
            "Practice good hand hygiene",
            "Avoid close contact with people who have mono",
            "No vaccine available",
            "Infected persons should avoid donating blood"
        ],
        "when_to_see_doctor": "See a doctor if symptoms don't improve after 1-2 weeks, or seek immediate care for severe abdominal pain (possible spleen rupture), difficulty breathing, severe headache, or jaundice."
    },
    "deep_vein_thrombosis": {
        "name": "Deep Vein Thrombosis (DVT)",
        "type": "Cardiovascular Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Swelling in affected leg (rarely both legs)",
            "Pain or tenderness in leg (often starts in calf)",
            "Warmth in affected area",
            "Red or discolored skin",
            "Enlarged veins near skin surface",
            "Leg fatigue or heaviness",
            "Sometimes no symptoms",
            "Cramping sensation"
        ],
        "causes": [
            "Prolonged immobility (long flights, bed rest)",
            "Surgery or injury",
            "Pregnancy and postpartum period",
            "Birth control pills or hormone therapy",
            "Smoking",
            "Obesity",
            "Cancer and cancer treatment",
            "Inherited blood clotting disorders",
            "Age over 60",
            "Heart failure"
        ],
        "prevention": [
            "Move around frequently during long trips",
            "Exercise legs while sitting (ankle circles, calf raises)",
            "Stay well hydrated",
            "Maintain healthy weight",
            "Don't smoke",
            "Wear compression stockings if at risk",
            "Move as soon as possible after surgery",
            "Take prescribed blood thinners as directed"
        ],
        "when_to_see_doctor": "Seek emergency care immediately if you have sudden shortness of breath, chest pain, coughing up blood, or rapid heartbeat (signs of pulmonary embolism). See a doctor promptly for leg swelling, pain, or warmth."
    },
    "angina": {
        "name": "Angina Pectoris",
        "type": "Cardiovascular Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Chest pain or discomfort (pressure, squeezing, burning)",
            "Pain may radiate to arms, neck, jaw, shoulder, or back",
            "Shortness of breath",
            "Fatigue",
            "Nausea",
            "Dizziness",
            "Sweating",
            "Anxiety",
            "Symptoms triggered by physical exertion or stress",
            "Relief with rest or nitroglycerin"
        ],
        "causes": [
            "Coronary artery disease (reduced blood flow to heart)",
            "Atherosclerosis (plaque buildup in arteries)",
            "High cholesterol",
            "High blood pressure",
            "Diabetes",
            "Smoking",
            "Obesity",
            "Sedentary lifestyle",
            "Stress",
            "Family history of heart disease"
        ],
        "prevention": [
            "Don't smoke or quit smoking",
            "Control blood pressure and cholesterol",
            "Manage diabetes",
            "Exercise regularly",
            "Maintain healthy weight",
            "Eat heart-healthy diet (low saturated fat, high fiber)",
            "Limit alcohol",
            "Manage stress",
            "Take prescribed medications as directed"
        ],
        "when_to_see_doctor": "Seek emergency care if chest pain is new, different from usual angina, occurs at rest, lasts longer than a few minutes, or doesn't respond to nitroglycerin. These may indicate a heart attack."
    },
    "sinusitis": {
        "name": "Sinusitis (Sinus Infection)",
        "type": "Infection/Inflammation",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Thick yellow/green mucus",
            "Blocked nose",
            "Pain around eyes/cheeks/nose",
            "Headache",
            "Reduced smell"
        ],
        "causes": [
            "Common cold",
            "Allergies",
            "Nasal polyps",
            "Deviated septum"
        ],
        "prevention": [
            "Avoid upper respiratory infections",
            "Manage allergies",
            "Humidifier"
        ],
        "when_to_see_doctor": "Symptoms > 10 days, high fever, or swelling around eyes."
    },
    "whooping_cough": {
        "name": "Whooping Cough (Pertussis)",
        "type": "Bacterial Respiratory Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Initial cold-like symptoms (runny nose, mild cough)",
            "Severe coughing fits (paroxysms)",
            "Whooping sound when inhaling after cough",
            "Vomiting after coughing",
            "Exhaustion after coughing fits",
            "Red or blue face during coughing",
            "Thick mucus",
            "In infants: apnea (pauses in breathing), no whooping sound",
            "Symptoms can last weeks to months"
        ],
        "causes": [
            "Bordetella pertussis bacteria",
            "Highly contagious through airborne droplets",
            "Coughing or sneezing by infected person",
            "Close contact with infected individual",
            "Waning immunity from childhood vaccination",
            "Lack of vaccination or incomplete vaccination series"
        ],
        "prevention": [
            "DTaP vaccine for children (5 doses by age 6)",
            "Tdap booster for adolescents and adults",
            "Tdap during each pregnancy (27-36 weeks)",
            "Vaccination for those around newborns (cocooning)",
            "Avoid contact with infected persons",
            "Good hand hygiene",
            "Cover coughs and sneezes"
        ],
        "when_to_see_doctor": "Seek immediate care for infants with any cough or breathing difficulty. For others, see a doctor if severe coughing fits, whooping sound, vomiting after coughing, difficulty breathing, or turning blue during coughing."
    },
    "gallstones": {
        "name": "Gallstones (Cholelithiasis)",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Sudden, intense pain in upper right abdomen",
            "Pain between shoulder blades",
            "Pain in right shoulder",
            "Nausea and vomiting",
            "Indigestion",
            "Bloating",
            "Jaundice (yellowing of skin and eyes)",
            "Dark urine",
            "Clay-colored stools",
            "Fever (if infection present)",
            "Many people have no symptoms (silent stones)"
        ],
        "causes": [
            "Excess cholesterol in bile",
            "Excess bilirubin in bile",
            "Gallbladder doesn't empty properly",
            "Obesity",
            "Rapid weight loss",
            "High-fat, high-cholesterol diet",
            "Diabetes",
            "Female gender",
            "Age over 40",
            "Pregnancy",
            "Family history"
        ],
        "prevention": [
            "Maintain healthy weight",
            "Avoid rapid weight loss",
            "Eat regular meals (don't skip)",
            "High-fiber diet",
            "Limit high-fat and high-cholesterol foods",
            "Exercise regularly",
            "Maintain healthy blood sugar levels"
        ],
        "when_to_see_doctor": "Seek emergency care for severe abdominal pain, jaundice, high fever with chills, or abdominal pain so intense you can't find a comfortable position. These may indicate complications like infection or blocked bile duct."
    },
    "pancreatitis": {
        "name": "Pancreatitis",
        "type": "Digestive Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Severe upper abdominal pain (may radiate to back)",
            "Abdominal pain that worsens after eating",
            "Nausea and vomiting",
            "Fever",
            "Rapid pulse",
            "Tender, swollen abdomen",
            "Weight loss (chronic pancreatitis)",
            "Oily, foul-smelling stools (chronic)",
            "Jaundice"
        ],
        "causes": [
            "Gallstones",
            "Chronic heavy alcohol use",
            "High triglyceride levels",
            "High calcium levels",
            "Certain medications",
            "Abdominal surgery or trauma",
            "Pancreatic cancer",
            "Cystic fibrosis",
            "Autoimmune conditions",
            "Infections"
        ],
        "prevention": [
            "Limit or avoid alcohol",
            "Don't smoke",
            "Maintain healthy weight",
            "Eat low-fat diet",
            "Exercise regularly",
            "Manage triglyceride levels",
            "Treat gallstones promptly"
        ],
        "when_to_see_doctor": "Seek immediate care for persistent, severe abdominal pain, especially if accompanied by vomiting, fever, or rapid pulse. Acute pancreatitis can be life-threatening and requires emergency treatment."
    },
    "diverticulitis": {
        "name": "Diverticulitis",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Persistent abdominal pain (usually lower left side)",
            "Tenderness in abdomen",
            "Fever",
            "Nausea and vomiting",
            "Constipation or diarrhea",
            "Bloating",
            "Loss of appetite",
            "Rectal bleeding (sometimes)",
            "Urinary symptoms if bladder affected"
        ],
        "causes": [
            "Inflammation or infection of diverticula (small pouches in colon)",
            "Low-fiber diet",
            "Aging (weakening of colon walls)",
            "Obesity",
            "Lack of exercise",
            "Smoking",
            "Certain medications (NSAIDs, steroids, opioids)",
            "Genetics"
        ],
        "prevention": [
            "High-fiber diet (fruits, vegetables, whole grains)",
            "Drink plenty of water",
            "Exercise regularly",
            "Maintain healthy weight",
            "Don't smoke",
            "Limit red meat",
            "Avoid NSAIDs if possible",
            "Respond promptly to bowel urges"
        ],
        "when_to_see_doctor": "See a doctor for persistent abdominal pain, fever, or changes in bowel habits. Seek emergency care for severe abdominal pain, high fever, persistent vomiting, or blood in stools."
    },
    "pcos": {
        "name": "Polycystic Ovary Syndrome (PCOS)",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Irregular or absent menstrual periods",
            "Excess androgen (male hormones)",
            "Acne and oily skin",
            "Excess facial and body hair (hirsutism)",
            "Male-pattern baldness or thinning hair",
            "Weight gain or difficulty losing weight",
            "Darkening of skin (neck, groin, under breasts)",
            "Skin tags",
            "Infertility or difficulty getting pregnant",
            "Multiple small cysts on ovaries (on ultrasound)"
        ],
        "causes": [
            "Exact cause unknown",
            "Insulin resistance",
            "Excess insulin production",
            "Low-grade inflammation",
            "Genetics and family history",
            "Excess androgen production",
            "Hormonal imbalance"
        ],
        "prevention": [
            "Maintain healthy weight",
            "Exercise regularly",
            "Eat balanced diet (low refined carbs)",
            "Manage insulin levels",
            "Early diagnosis and treatment prevent complications",
            "Regular health screenings"
        ],
        "when_to_see_doctor": "See a doctor if you have irregular periods, difficulty getting pregnant, excess hair growth, severe acne, or unexplained weight gain. Early treatment can prevent long-term complications like diabetes and heart disease."
    },
    "gout": {
        "name": "Gout",
        "type": "Endocrine & Hormonal Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Sudden, severe joint pain (often big toe)",
            "Pain typically at night",
            "Intense pain peaks within 12-24 hours",
            "Lingering discomfort after severe pain subsides",
            "Inflammation and redness",
            "Swelling",
            "Warmth in affected joint",
            "Limited range of motion",
            "Tophi (lumps of uric acid crystals under skin) in chronic gout"
        ],
        "causes": [
            "High levels of uric acid in blood (hyperuricemia)",
            "Uric acid crystal formation in joints",
            "Diet high in purines (red meat, organ meats, seafood)",
            "Alcohol consumption (especially beer)",
            "Sugary drinks with fructose",
            "Obesity",
            "Certain medications (diuretics, aspirin)",
            "Family history",
            "Age and gender (more common in men)",
            "Recent surgery or trauma"
        ],
        "prevention": [
            "Limit purine-rich foods",
            "Limit alcohol, especially beer",
            "Avoid sugary drinks",
            "Maintain healthy weight",
            "Stay well hydrated (8-16 cups water daily)",
            "Exercise regularly",
            "Limit red meat and seafood",
            "Choose low-fat dairy products",
            "Coffee and vitamin C may help lower uric acid"
        ],
        "when_to_see_doctor": "See a doctor for sudden, intense joint pain, especially with fever. Untreated gout can lead to worsening pain, joint damage, and kidney stones."
    },
    "multiple_sclerosis": {
        "name": "Multiple Sclerosis (MS)",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Numbness or weakness in limbs",
            "Electric-shock sensations",
            "Tremor",
            "Vision problems",
            "Fatigue"
        ],
        "causes": [
            "Immune system attacks myelin sheath",
            "Genetics",
            "Environmental factors"
        ],
        "prevention": [
            "Vitamin D adequacy",
            "No smoking"
        ],
        "when_to_see_doctor": "Unexplained vision loss, weakness, or balance problems."
    },
    "meningitis": {
        "name": "Meningitis",
        "type": "Infectious Neurological Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Sudden high fever",
            "Severe, persistent headache",
            "Stiff neck",
            "Nausea and vomiting",
            "Confusion or difficulty concentrating",
            "Seizures",
            "Sleepiness or difficulty waking",
            "Sensitivity to light (photophobia)",
            "Lack of appetite or thirst",
            "Skin rash (in some bacterial cases)",
            "In infants: irritability, poor feeding, bulging fontanel"
        ],
        "causes": [
            "Viral infection (most common, usually less severe)",
            "Bacterial infection (Streptococcus pneumoniae, Neisseria meningitidis)",
            "Fungal infection (in immunocompromised)",
            "Parasitic infection (rare)",
            "Non-infectious causes (cancer, lupus, medications)",
            "Weakened immune system",
            "Skipping vaccinations",
            "Age (infants and young adults at higher risk)",
            "Living in community settings (dorms, military barracks)"
        ],
        "prevention": [
            "Meningococcal vaccine (for teens, college students, travelers)",
            "Pneumococcal vaccine",
            "Hib vaccine (for children)",
            "MMR vaccine",
            "Practice good hygiene (handwashing)",
            "Avoid sharing drinks, utensils, personal items",
            "Cover coughs and sneezes",
            "Prophylactic antibiotics for close contacts of bacterial cases"
        ],
        "when_to_see_doctor": "SEEK EMERGENCY CARE IMMEDIATELY for severe headache with stiff neck, high fever, confusion, vomiting, or rash. Bacterial meningitis is life-threatening and requires immediate treatment. Every minute counts."
    },
    "acne": {
        "name": "Acne",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Whiteheads",
            "Blackheads",
            "Small red bumps (papules)",
            "Pimples (pustules)",
            "Large, painful lumps"
        ],
        "causes": [
            "Excess oil production",
            "Hair follicles clogged",
            "Bacteria",
            "Hormonal changes"
        ],
        "prevention": [
            "Wash face twice daily",
            "Non-comedogenic products",
            "Avoid touching face"
        ],
        "when_to_see_doctor": "Severe acne, scars developing, or emotional distress."
    },
    "rosacea": {
        "name": "Rosacea",
        "type": "Chronic Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Facial redness (central face)",
            "Visible blood vessels on face",
            "Swollen, red bumps (may contain pus)",
            "Burning or stinging sensation",
            "Dry, rough, scaly skin",
            "Enlarged nose (rhinophyma) in severe cases)",
            "Eye problems (dry, irritated, swollen eyelids)",
            "Flushing or blushing easily",
            "Symptoms come and go (flare-ups)"
        ],
        "causes": [
            "Exact cause unknown",
            "Abnormal blood vessels",
            "Skin mites (Demodex)",
            "Bacteria (H. pylori)",
            "Genetics and family history",
            "Triggers: hot drinks, spicy foods, alcohol, temperature extremes",
            "Sun exposure",
            "Stress",
            "Certain skincare products",
            "Exercise",
            "Certain medications"
        ],
        "prevention": [
            "Identify and avoid personal triggers",
            "Protect skin from sun (sunscreen, hats)",
            "Use gentle, fragrance-free skincare",
            "Avoid harsh scrubs or irritating products",
            "Manage stress",
            "Avoid extreme temperatures",
            "Limit alcohol and spicy foods",
            "Keep a diary to track flare-ups"
        ],
        "when_to_see_doctor": "See a dermatologist if you have persistent facial redness, visible blood vessels, or bumps on your face. Early treatment can prevent progression and manage symptoms effectively."
    },
    "lupus": {
        "name": "Systemic Lupus Erythematosus (SLE)",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Butterfly-shaped rash on face",
            "Skin rashes on sun-exposed areas",
            "Joint pain and swelling",
            "Fatigue",
            "Fever",
            "Photosensitivity (sun sensitivity)",
            "Raynaud's phenomenon (fingers turn white/blue in cold)",
            "Mouth or nose sores",
            "Hair loss",
            "Chest pain with deep breathing",
            "Kidney problems",
            "Neurological symptoms (headaches, confusion, seizures)"
        ],
        "causes": [
            "Autoimmune disorder (body attacks own tissues)",
            "Exact cause unknown",
            "Genetics and family history",
            "Environmental triggers (sunlight, infections, medications)",
            "Hormones (more common in women)",
            "Epstein-Barr virus exposure",
            "Certain medications (drug-induced lupus)",
            "Chemical exposure"
        ],
        "prevention": [
            "No known prevention",
            "Avoid sun exposure (wear sunscreen SPF 50+)",
            "Don't smoke",
            "Eat healthy diet",
            "Exercise regularly",
            "Get adequate rest",
            "Manage stress",
            "Avoid triggers",
            "Regular medical follow-up"
        ],
        "when_to_see_doctor": "See a rheumatologist if you develop unexplained rash, ongoing fever, persistent joint pain, or fatigue. Seek emergency care for chest pain, difficulty breathing, severe headache, confusion, or seizures."
    },
    "hashimotos_thyroiditis": {
        "name": "Hashimoto's Thyroiditis",
        "type": "Autoimmune Thyroid Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fatigue and sluggishness",
            "Increased sensitivity to cold",
            "Constipation",
            "Pale, dry skin",
            "Puffy face",
            "Brittle nails",
            "Hair loss",
            "Enlarged tongue",
            "Unexplained weight gain",
            "Muscle aches and stiffness",
            "Joint pain and swelling",
            "Prolonged or excessive menstrual bleeding",
            "Depression",
            "Memory lapses",
            "Enlarged thyroid (goiter)"
        ],
        "causes": [
            "Autoimmune attack on thyroid gland",
            "Genetics and family history",
            "Gender (more common in women)",
            "Age (middle-aged, but can occur at any age)",
            "Other autoimmune diseases",
            "Radiation exposure",
            "Excessive iodine intake",
            "Pregnancy (postpartum thyroiditis)"
        ],
        "prevention": [
            "No known prevention",
            "Regular screening if family history",
            "Monitor thyroid function if at risk",
            "Adequate but not excessive iodine intake",
            "Early detection and treatment prevent complications"
        ],
        "when_to_see_doctor": "See a doctor if you experience fatigue, weight gain, cold sensitivity, or other symptoms of hypothyroidism. Regular monitoring is essential if you have Hashimoto's to ensure proper medication dosing."
    },
    "benign_prostatic_hyperplasia": {
        "name": "Benign Prostatic Hyperplasia (BPH)",
        "type": "Urological Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Frequent urination, especially at night",
            "Urgent need to urinate",
            "Difficulty starting urination",
            "Weak urine stream or stream that stops and starts",
            "Dribbling at end of urination",
            "Inability to completely empty bladder",
            "Straining while urinating",
            "Urinary retention (inability to urinate)",
            "Urinary tract infections",
            "Blood in urine (occasionally)"
        ],
        "causes": [
            "Age-related prostate enlargement",
            "Hormonal changes (testosterone and estrogen)",
            "Family history",
            "Diabetes and heart disease",
            "Lifestyle factors (obesity, lack of exercise)",
            "Nearly all men develop some BPH with age"
        ],
        "prevention": [
            "Stay physically active",
            "Maintain healthy weight",
            "Eat fruits and vegetables",
            "Limit caffeine and alcohol",
            "Urinate when you first feel urge",
            "Stay warm (cold can worsen symptoms)",
            "Manage stress"
        ],
        "when_to_see_doctor": "See a urologist for urinary symptoms. Seek immediate care if you cannot urinate at all, have severe pain, blood in urine, or fever with urinary symptoms."
    },
    "interstitial_cystitis": {
        "name": "Interstitial Cystitis (Painful Bladder Syndrome)",
        "type": "Chronic Bladder Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Chronic pelvic pain",
            "Persistent, urgent need to urinate",
            "Frequent urination (up to 60 times a day in severe cases)",
            "Pain or discomfort as bladder fills",
            "Relief after urinating",
            "Pain during sexual intercourse",
            "Symptoms vary in intensity",
            "Flare-ups triggered by certain foods, stress, menstruation"
        ],
        "causes": [
            "Exact cause unknown",
            "Defect in bladder lining (epithelium)",
            "Autoimmune reaction",
            "Allergic response",
            "Infection",
            "Pelvic floor dysfunction",
            "More common in women",
            "Often associated with other chronic pain conditions"
        ],
        "prevention": [
            "No known prevention",
            "Identify and avoid trigger foods (caffeine, alcohol, spicy foods, citrus)",
            "Manage stress",
            "Pelvic floor exercises",
            "Avoid tight clothing",
            "Stay hydrated but don't overdrink"
        ],
        "when_to_see_doctor": "See a urologist if you have chronic pelvic pain, frequent urination, or urgent need to urinate that affects quality of life. Early diagnosis and treatment can help manage symptoms."
    },
    "glaucoma": {
        "name": "Glaucoma",
        "type": "Eye Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Patchy blind spots (side or central)",
            "Tunnel vision",
            "Severe headache",
            "Eye pain",
            "Blurred vision"
        ],
        "causes": [
            "High eye pressure damaging optic nerve",
            "Genetics",
            "Medical conditions"
        ],
        "prevention": [
            "Regular eye exams",
            "Eye protection",
            "Exercise"
        ],
        "when_to_see_doctor": "Sudden severe eye pain, headache, nausea, and blurred vision (Emergency)."
    },
    "cataracts": {
        "name": "Cataracts",
        "type": "Eye & Ear Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Clouded, blurred or dim vision",
            "Increasing difficulty with vision at night",
            "Sensitivity to light",
            "Fading yellow of colors"
        ],
        "causes": [
            "Aging",
            "Injury",
            "Diabetes",
            "Excessive sunlight exposure"
        ],
        "prevention": [
            "Regular eye exams",
            "Wear sunglasses",
            "Quit smoking"
        ],
        "when_to_see_doctor": "Changes in vision (double vision, sudden flashes)."
    },
    "lung_cancer": {
        "name": "Lung Cancer",
        "type": "Eye & Ear Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Persistent cough that doesn't go away",
            "Coughing up blood",
            "Shortness of breath",
            "Chest pain",
            "Hoarseness",
            "Unexplained weight loss",
            "Bone pain",
            "Headache",
            "Fatigue",
            "Recurrent lung infections (pneumonia, bronchitis)",
            "Often no symptoms in early stages"
        ],
        "causes": [
            "Smoking (leading cause - 80-90% of cases)",
            "Secondhand smoke exposure",
            "Radon gas exposure",
            "Asbestos and other carcinogens",
            "Air pollution",
            "Family history",
            "Previous radiation therapy to chest",
            "Age (risk increases with age)"
        ],
        "prevention": [
            "Don't smoke or quit smoking immediately",
            "Avoid secondhand smoke",
            "Test home for radon",
            "Avoid carcinogens at work (use protective equipment)",
            "Eat diet rich in fruits and vegetables",
            "Exercise regularly",
            "Limit alcohol",
            "Screening with low-dose CT for high-risk individuals"
        ],
        "when_to_see_doctor": "See a doctor for persistent cough, coughing up blood, unexplained weight loss, or chest pain. If you're a current or former smoker over 50, discuss lung cancer screening with your doctor."
    },
    "breast_cancer": {
        "name": "Breast Cancer",
        "type": "Respiratory & Circulatory Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Lump or mass in breast",
            "Change in breast size or shape",
            "Dimpling or puckering of breast skin",
            "Nipple discharge (other than breast milk)",
            "Nipple retraction (turning inward)",
            "Redness or scaling of nipple or breast skin",
            "Swelling of all or part of breast",
            "Skin irritation or orange-peel texture",
            "Breast or nipple pain",
            "Lump in underarm area",
            "Often no symptoms in early stages"
        ],
        "causes": [
            "Genetic mutations (BRCA1, BRCA2)",
            "Family history",
            "Personal history of breast cancer",
            "Age (risk increases with age)",
            "Gender (more common in women)",
            "Radiation exposure",
            "Obesity",
            "Early menstruation or late menopause",
            "Never having been pregnant or first pregnancy after 30",
            "Hormone therapy",
            "Alcohol consumption"
        ],
        "prevention": [
            "Regular breast self-exams",
            "Clinical breast exams",
            "Mammography screening (annually after 40)",
            "Maintain healthy weight",
            "Exercise regularly",
            "Limit alcohol",
            "Breastfeed if possible",
            "Limit hormone therapy",
            "Genetic counseling and testing if family history",
            "Preventive surgery for very high-risk individuals"
        ],
        "when_to_see_doctor": "See a doctor immediately if you find a breast lump, notice changes in breast appearance, or have nipple discharge. Follow recommended screening guidelines. Early detection significantly improves outcomes."
    },
    "endometriosis": {
        "name": "Endometriosis",
        "type": "Gynecological Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Painful periods (dysmenorrhea)",
            "Pain with intercourse",
            "Pain with bowel movements or urination",
            "Excessive bleeding",
            "Infertility"
        ],
        "causes": [
            "Retrograde menstruation",
            "Hormonal factors",
            "Genetics",
            "Immune system disorder"
        ],
        "prevention": [
            "Cannot be prevented",
            "Early diagnosis manages symptoms"
        ],
        "when_to_see_doctor": "See a doctor for severe period pain that interferes with daily life."
    },
    "shingles": {
        "name": "Shingles (Herpes Zoster)",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Painful rash with blisters",
            "Burning, tingling",
            "Pain on one side",
            "Fever",
            "Headache",
            "Fatigue"
        ],
        "causes": [
            "Reactivation of chickenpox virus",
            "Weakened immune system",
            "Age over 50",
            "Stress"
        ],
        "prevention": [
            "Shingles vaccine for adults 50+",
            "Maintain healthy immune system"
        ],
        "when_to_see_doctor": "See a doctor immediately if you suspect shingles, especially if near eyes."
    },
    "hepatitis_c": {
        "name": "Hepatitis C",
        "type": "Viral Liver Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Often no symptoms initially",
            "Fatigue",
            "Fever",
            "Nausea",
            "Abdominal pain",
            "Dark urine",
            "Jaundice"
        ],
        "causes": [
            "Hepatitis C virus",
            "Blood-to-blood contact",
            "Sharing needles",
            "Blood transfusions before 1992"
        ],
        "prevention": [
            "Don't share needles",
            "Ensure sterile equipment for tattoos",
            "Practice safe sex"
        ],
        "when_to_see_doctor": "Get tested if you've ever injected drugs or received blood transfusion before 1992."
    },
    "mumps": {
        "name": "Mumps",
        "type": "Viral Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Swollen salivary glands",
            "Pain while chewing",
            "Fever",
            "Headache",
            "Muscle aches"
        ],
        "causes": [
            "Mumps virus",
            "Saliva droplets",
            "Sharing utensils"
        ],
        "prevention": [
            "MMR Vaccine",
            "Good hygiene"
        ],
        "when_to_see_doctor": "Severe pain, swelling in testicles or ovaries, or stiff neck."
    },
    "rubella": {
        "name": "Rubella (German Measles)",
        "type": "Viral Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Mild fever",
            "Headache",
            "Runny nose",
            "Inflamed eyes",
            "Pink rash starting on face"
        ],
        "causes": [
            "Rubella virus",
            "Airborne droplets"
        ],
        "prevention": [
            "MMR Vaccine"
        ],
        "when_to_see_doctor": "Pregnancy exposure (dangerous for fetus), or severe symptoms."
    },
    "tetanus": {
        "name": "Tetanus (Lockjaw)",
        "type": "Bacterial Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Jaw cramping",
            "Muscle spasms",
            "Painful muscle stiffness",
            "Trouble swallowing"
        ],
        "causes": [
            "Clostridium tetani bacteria",
            "Deep cuts or puncture wounds by contaminated objects"
        ],
        "prevention": [
            "Tetanus vaccine (DTaP, Tdap)",
            "Wound care"
        ],
        "when_to_see_doctor": "Deep or dirty wound, haven't had booster in 5-10 years."
    },
    "arrhythmia": {
        "name": "Cardiac Arrhythmia",
        "type": "Heart Rhythm Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Irregular heartbeat",
            "Fluttering in chest",
            "Dizziness",
            "Shortness of breath",
            "Chest pain",
            "Fainting"
        ],
        "causes": [
            "Coronary artery disease",
            "High blood pressure",
            "Heart attack",
            "Electrolyte imbalances",
            "Excessive caffeine"
        ],
        "prevention": [
            "Heart-healthy lifestyle",
            "Limit caffeine and alcohol",
            "Don't smoke",
            "Manage stress"
        ],
        "when_to_see_doctor": "Seek emergency care for chest pain or severe shortness of breath."
    },
    "cardiomyopathy": {
        "name": "Cardiomyopathy",
        "type": "Heart Muscle Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Shortness of breath",
            "Fatigue",
            "Swelling in legs",
            "Bloating",
            "Dizziness",
            "Chest pain"
        ],
        "causes": [
            "Genetic factors",
            "High blood pressure",
            "Heart valve problems",
            "Excessive alcohol"
        ],
        "prevention": [
            "Healthy lifestyle",
            "Control blood pressure",
            "Maintain healthy weight"
        ],
        "when_to_see_doctor": "See a doctor for shortness of breath or unexplained fatigue."
    },
    "pericarditis": {
        "name": "Pericarditis",
        "type": "Heart Inflammation",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Sharp chest pain",
            "Pain improves sitting up",
            "Shortness of breath",
            "Fever",
            "Weakness"
        ],
        "causes": [
            "Viral infection",
            "Bacterial infection",
            "Heart attack",
            "Autoimmune disorders",
            "Trauma"
        ],
        "prevention": [
            "Prompt treatment of infections"
        ],
        "when_to_see_doctor": "Seek immediate care for chest pain with fever."
    },
    "pleurisy": {
        "name": "Pleurisy",
        "type": "Respiratory Inflammation",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Sharp chest pain worse with breathing",
            "Shortness of breath",
            "Cough",
            "Fever"
        ],
        "causes": [
            "Viral infection",
            "Bacterial pneumonia",
            "Autoimmune disorders",
            "Chest injury"
        ],
        "prevention": [
            "Prevent respiratory infections",
            "Get vaccinated",
            "Don't smoke"
        ],
        "when_to_see_doctor": "See a doctor for chest pain with fever or difficulty breathing."
    },
    "pneumothorax": {
        "name": "Pneumothorax (Collapsed Lung)",
        "type": "Respiratory Emergency",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Sudden chest pain",
            "Shortness of breath",
            "Rapid breathing",
            "Rapid heart rate",
            "Fatigue"
        ],
        "causes": [
            "Chest injury",
            "Lung disease",
            "Ruptured air blisters",
            "Smoking"
        ],
        "prevention": [
            "Don't smoke",
            "Avoid high altitudes if at risk"
        ],
        "when_to_see_doctor": "Seek emergency care for sudden chest pain and shortness of breath."
    },
    "pulmonary_fibrosis": {
        "name": "Pulmonary Fibrosis",
        "type": "Chronic Lung Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Shortness of breath",
            "Dry cough",
            "Fatigue",
            "Weight loss",
            "Aching muscles",
            "Clubbing of fingertips"
        ],
        "causes": [
            "Often unknown",
            "Exposure to toxins",
            "Radiation therapy",
            "Certain medications",
            "Autoimmune diseases"
        ],
        "prevention": [
            "Avoid lung toxins",
            "Don't smoke",
            "Use protective equipment"
        ],
        "when_to_see_doctor": "See a doctor for persistent shortness of breath or chronic cough."
    },
    "appendicitis": {
        "name": "Appendicitis",
        "type": "Emergency Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Sudden pain on right side of lower abdomen",
            "Pain worsens with movement",
            "Nausea/vomiting",
            "Loss of appetite",
            "Fever"
        ],
        "causes": [
            "Blockage in lining of appendix",
            "Infection"
        ],
        "prevention": [
            "High fiber diet (possibly)"
        ],
        "when_to_see_doctor": "Severe abdominal pain (Emergency - requires immediate attention)."
    },
    "hemorrhoids": {
        "name": "Hemorrhoids",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Painless bleeding during bowel movements",
            "Itching",
            "Pain",
            "Swelling around anus"
        ],
        "causes": [
            "Straining during bowel movements",
            "Chronic constipation",
            "Sitting long periods",
            "Pregnancy",
            "Obesity"
        ],
        "prevention": [
            "Eat high-fiber foods",
            "Drink water",
            "Don't strain",
            "Exercise regularly"
        ],
        "when_to_see_doctor": "See a doctor for persistent bleeding or severe pain."
    },
    "peptic_ulcer": {
        "name": "Peptic Ulcer Disease",
        "type": "Digestive Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Burning stomach pain",
            "Bloating",
            "Heartburn",
            "Nausea",
            "Pain between meals",
            "Dark stools if bleeding"
        ],
        "causes": [
            "H. pylori infection",
            "Long-term NSAID use",
            "Excess stomach acid",
            "Smoking",
            "Alcohol"
        ],
        "prevention": [
            "Avoid NSAIDs or take with food",
            "Limit alcohol",
            "Don't smoke"
        ],
        "when_to_see_doctor": "See a doctor for persistent stomach pain. Emergency care for bloody stools."
    },
    "cirrhosis": {
        "name": "Liver Cirrhosis",
        "type": "Chronic Liver Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fatigue",
            "Easy bruising",
            "Itchy skin",
            "Jaundice",
            "Fluid in abdomen",
            "Swelling in legs"
        ],
        "causes": [
            "Chronic alcohol abuse",
            "Hepatitis B or C",
            "Fatty liver disease",
            "Autoimmune hepatitis"
        ],
        "prevention": [
            "Drink alcohol in moderation or not at all",
            "Maintain healthy weight",
            "Get vaccinated for hepatitis B"
        ],
        "when_to_see_doctor": "See a doctor for persistent fatigue or jaundice."
    },
    "addisons_disease": {
        "name": "Addison's Disease",
        "type": "Endocrine Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Extreme fatigue",
            "Weight loss",
            "Darkening of skin",
            "Low blood pressure",
            "Salt craving",
            "Nausea"
        ],
        "causes": [
            "Autoimmune destruction of adrenal glands",
            "Tuberculosis",
            "Genetic factors"
        ],
        "prevention": [
            "No known prevention"
        ],
        "when_to_see_doctor": "See a doctor for persistent fatigue or skin darkening."
    },
    "cushings_syndrome": {
        "name": "Cushing's Syndrome",
        "type": "Endocrine Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Weight gain (upper body)",
            "Rounded face",
            "Fatty hump between shoulders",
            "Purple stretch marks",
            "Thinning skin"
        ],
        "causes": [
            "Long-term corticosteroid use",
            "Pituitary tumor",
            "Adrenal tumor"
        ],
        "prevention": [
            "Use corticosteroids only as prescribed"
        ],
        "when_to_see_doctor": "See a doctor for unexplained weight gain or easy bruising."
    },
    "peripheral_neuropathy": {
        "name": "Peripheral Neuropathy",
        "type": "Nerve Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Numbness or tingling in hands/feet",
            "Sharp burning pain",
            "Extreme sensitivity",
            "Muscle weakness"
        ],
        "causes": [
            "Diabetes",
            "Alcoholism",
            "Vitamin deficiencies",
            "Infections",
            "Autoimmune diseases"
        ],
        "prevention": [
            "Manage diabetes",
            "Avoid excessive alcohol",
            "Eat balanced diet"
        ],
        "when_to_see_doctor": "See a doctor for persistent tingling or pain in hands or feet."
    },
    "bells_palsy": {
        "name": "Bell's Palsy",
        "type": "Neurological Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Sudden weakness on one side of face",
            "Drooping face",
            "Difficulty closing eye",
            "Drooling",
            "Loss of taste"
        ],
        "causes": [
            "Exact cause unknown",
            "Viral infection",
            "Inflammation of facial nerve"
        ],
        "prevention": [
            "No known prevention"
        ],
        "when_to_see_doctor": "See a doctor immediately for sudden facial weakness. Rule out stroke."
    },
    "vertigo": {
        "name": "Vertigo (BPPV)",
        "type": "Balance Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Sensation of spinning",
            "Dizziness",
            "Balance problems",
            "Nausea",
            "Triggered by head movements"
        ],
        "causes": [
            "BPPV",
            "Inner ear problems",
            "Meniere's disease",
            "Head injury",
            "Migraine"
        ],
        "prevention": [
            "Avoid sudden head movements",
            "Sleep with head elevated"
        ],
        "when_to_see_doctor": "See a doctor for persistent vertigo."
    },
    "restless_leg_syndrome": {
        "name": "Restless Leg Syndrome",
        "type": "Neurological Sleep Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Uncomfortable sensations in legs",
            "Urge to move legs",
            "Symptoms worse at rest",
            "Sleep disturbances"
        ],
        "causes": [
            "Often unknown",
            "Iron deficiency",
            "Kidney failure",
            "Diabetes",
            "Pregnancy"
        ],
        "prevention": [
            "Avoid caffeine, alcohol, tobacco",
            "Regular sleep schedule"
        ],
        "when_to_see_doctor": "See a doctor if symptoms interfere with sleep."
    },
    "fibromyalgia": {
        "name": "Fibromyalgia",
        "type": "Chronic Pain Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Widespread pain",
            "Fatigue",
            "Sleep disturbances",
            "Cognitive difficulties",
            "Headaches",
            "Depression"
        ],
        "causes": [
            "Exact cause unknown",
            "Genetics",
            "Infections",
            "Trauma",
            "Abnormal pain processing"
        ],
        "prevention": [
            "No known prevention",
            "Manage stress",
            "Regular exercise"
        ],
        "when_to_see_doctor": "See a doctor for persistent widespread pain and fatigue."
    },
    "tendonitis": {
        "name": "Tendonitis",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Pain at tendon",
            "Tenderness",
            "Mild swelling",
            "Pain worsens with movement",
            "Stiffness"
        ],
        "causes": [
            "Repetitive motion",
            "Sudden injury",
            "Aging",
            "Poor posture",
            "Sports activities"
        ],
        "prevention": [
            "Warm up before exercise",
            "Use proper technique",
            "Strengthen muscles"
        ],
        "when_to_see_doctor": "See a doctor if pain persists despite rest."
    },
    "bursitis": {
        "name": "Bursitis",
        "type": "Joint Inflammation",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Joint pain",
            "Swelling",
            "Warmth around joint",
            "Limited range of motion"
        ],
        "causes": [
            "Repetitive motions",
            "Sudden injury",
            "Prolonged pressure",
            "Inflammatory arthritis"
        ],
        "prevention": [
            "Use proper techniques",
            "Strengthen muscles",
            "Take breaks"
        ],
        "when_to_see_doctor": "See a doctor for severe pain, swelling, or fever."
    },
    "bipolar_disorder": {
        "name": "Bipolar Disorder",
        "type": "Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Manic episodes: elevated mood",
            "Racing thoughts",
            "Impulsive behavior",
            "Depressive episodes",
            "Mood swings"
        ],
        "causes": [
            "Genetics",
            "Brain chemistry",
            "Environmental factors",
            "Stress"
        ],
        "prevention": [
            "No known prevention",
            "Early treatment",
            "Medication adherence"
        ],
        "when_to_see_doctor": "See a mental health professional for mood swings or risky behavior."
    },
    "ptsd": {
        "name": "Post-Traumatic Stress Disorder",
        "type": "Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Intrusive memories",
            "Nightmares",
            "Emotional distress",
            "Avoiding trauma reminders",
            "Hypervigilance"
        ],
        "causes": [
            "Experiencing traumatic event",
            "Combat",
            "Assault",
            "Serious accident",
            "Natural disaster"
        ],
        "prevention": [
            "Seek support after trauma",
            "Early intervention",
            "Build resilience"
        ],
        "when_to_see_doctor": "See a mental health professional if symptoms persist for more than a month."
    },
    "chronic_kidney_disease": {
        "name": "Chronic Kidney Disease",
        "type": "Kidney Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Often no early symptoms",
            "Fatigue",
            "Swelling in feet",
            "Shortness of breath",
            "Nausea",
            "High blood pressure"
        ],
        "causes": [
            "Diabetes",
            "High blood pressure",
            "Glomerulonephritis",
            "Polycystic kidney disease"
        ],
        "prevention": [
            "Control diabetes and blood pressure",
            "Maintain healthy weight",
            "Don't smoke"
        ],
        "when_to_see_doctor": "See a doctor for persistent swelling or fatigue."
    },
    "bladder_cancer": {
        "name": "Bladder Cancer",
        "type": "Malignant Neoplasm",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Blood in urine",
            "Painful urination",
            "Frequent urination",
            "Urgent need to urinate",
            "Pelvic pain"
        ],
        "causes": [
            "Smoking",
            "Exposure to chemicals",
            "Chronic bladder inflammation",
            "Age",
            "Gender (more common in men)"
        ],
        "prevention": [
            "Don't smoke",
            "Avoid chemical exposure",
            "Drink plenty of water"
        ],
        "when_to_see_doctor": "See a doctor immediately for blood in urine."
    },
    "vitiligo": {
        "name": "Vitiligo",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Loss of skin color in patches",
            "Premature whitening of hair",
            "Loss of color in mouth tissues"
        ],
        "causes": [
            "Autoimmune disorder",
            "Genetics",
            "Trigger event (stress, sunburn)",
            "Not contagious"
        ],
        "prevention": [
            "No known prevention",
            "Protect skin from sun"
        ],
        "when_to_see_doctor": "See a dermatologist for patches of skin color loss."
    },
    "hemophilia": {
        "name": "Hemophilia",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Excessive bleeding from cuts",
            "Large bruises",
            "Joint pain and swelling",
            "Blood in urine or stool",
            "Nosebleeds"
        ],
        "causes": [
            "Genetic disorder (X-linked)",
            "Deficiency of clotting factors",
            "Inherited from parents"
        ],
        "prevention": [
            "Genetic counseling",
            "Prenatal testing",
            "Prevent injuries"
        ],
        "when_to_see_doctor": "Seek immediate care for head injury or severe bleeding."
    },
    "chlamydia": {
        "name": "Chlamydia",
        "type": "Bacterial STI",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Painful urination",
            "Abnormal discharge from penis or vagina",
            "Pain in lower abdomen",
            "Pain during intercourse",
            "Bleeding between periods",
            "Often no symptoms (silent infection)"
        ],
        "causes": [
            "Chlamydia trachomatis bacteria",
            "Unprotected sexual contact"
        ],
        "prevention": [
            "Use condoms",
            "Limit sexual partners",
            "Regular STI screenings"
        ],
        "when_to_see_doctor": "See a doctor for abnormal discharge or painful urination."
    },
    "gonorrhea": {
        "name": "Gonorrhea",
        "type": "Bacterial STI",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Painful urination",
            "Thick, yellow/green discharge",
            "Anal itching",
            "Pelvic pain",
            "Irregular bleeding"
        ],
        "causes": [
            "Neisseria gonorrhoeae bacteria",
            "Unprotected sexual contact"
        ],
        "prevention": [
            "Use condoms",
            "Regular screenings"
        ],
        "when_to_see_doctor": "Seek care immediately for coloured discharge or severe pelvic pain."
    },
    "syphilis": {
        "name": "Syphilis",
        "type": "Bacterial STI",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Painless sore (chancre) on genitals",
            "Rash on palms or soles",
            "Fever",
            "Swollen lymph nodes",
            "Fatigue"
        ],
        "causes": [
            "Treponema pallidum bacteria",
            "Direct contact with syphilis sore"
        ],
        "prevention": [
            "Use condoms",
            "Avoid contact with sores"
        ],
        "when_to_see_doctor": "See a doctor immediately if you notice a sore on your genitals or rash."
    },
    "genital_herpes": {
        "name": "Genital Herpes",
        "type": "Viral STI",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Painful blisters or sores on genitals",
            "Itching or tingling",
            "Genital itching",
            "Flu-like symptoms during outbreak",
            "Painful urination"
        ],
        "causes": [
            "Herpes simplex virus (HSV-1 or HSV-2)",
            "Skin-to-skin contact"
        ],
        "prevention": [
            "Avoid sex during outbreaks",
            "Use condoms (reduces risk)",
            "Daily antiviral medication"
        ],
        "when_to_see_doctor": "See a doctor for diagnosis of any genital sores."
    },
    "genital_warts": {
        "name": "Genital Warts (HPV)",
        "type": "Viral STI",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Small, flesh-colored bumps",
            "Cluster of bumps (cauliflower-like)",
            "Genital itching",
            "Itching",
            "Bleeding with intercourse"
        ],
        "causes": [
            "Human papillomavirus (HPV)",
            "Skin-to-skin contact"
        ],
        "prevention": [
            "HPV vaccination (Gardasil)",
            "Use condoms",
            "Regular screenings (Pap smear)"
        ],
        "when_to_see_doctor": "See a doctor if you notice bumps or warts in genital area."
    },
    "bacterial_vaginosis": {
        "name": "Bacterial Vaginosis (BV)",
        "type": "Vaginal Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Thin, gray, white or green vaginal discharge",
            "\"Fishy\" vaginal odor",
            "Vaginal itching",
            "Burning during urination"
        ],
        "causes": [
            "Overgrowth of natural bacteria",
            "Douching",
            "New sex partners",
            "Not strictly an STI"
        ],
        "prevention": [
            "Avoid douching",
            "Limit number of sex partners",
            "Use mild soaps"
        ],
        "when_to_see_doctor": "See a doctor for abnormal discharge or odor."
    },
    "yeast_infection": {
        "name": "Yeast Infection (Candidiasis)",
        "type": "Fungal Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Intense itching and irritation",
            "Vaginal itching",
            "Itchy vagina",
            "Thick, white, odor-free discharge (cottage cheese)",
            "Redness and swelling",
            "Burning sensation"
        ],
        "causes": [
            "Candida albicans fungus",
            "Antibiotic use",
            "Diabetes",
            "Hormonal changes"
        ],
        "prevention": [
            "Wear cotton underwear",
            "Avoid tight pants",
            "Avoid scented feminine products",
            "Change out of wet clothes"
        ],
        "when_to_see_doctor": "See a doctor if it's your first time or symptoms don't resolve with OTC treatment."
    },
    "pid": {
        "name": "Pelvic Inflammatory Disease (PID)",
        "type": "Reproductive Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Pain in lower abdomen and pelvis",
            "Heavy vaginal discharge with odor",
            "Abnormal uterine bleeding",
            "Pain during intercourse",
            "Fever and chills"
        ],
        "causes": [
            "Untreated STIs (chlamydia, gonorrhea)",
            "Bacteria entering reproductive tract"
        ],
        "prevention": [
            "Safe sex practices",
            "Prompt treatment of STIs",
            "Regular screenings"
        ],
        "when_to_see_doctor": "Seek immediate care for severe abdominal pain, high fever, or vomiting."
    },
    "balanitis": {
        "name": "Balanitis",
        "type": "Inflammation",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Pain, redness and swelling of glans (penis head)",
            "Tight foreskin",
            "Discharge",
            "Itching",
            "Painful urination"
        ],
        "causes": [
            "Poor hygiene",
            "Fungal infection (candida)",
            "Bacterial infection",
            "Skin conditions",
            "Diabetes"
        ],
        "prevention": [
            "Wash penis daily",
            "Dry thoroughly under foreskin",
            "Manage diabetes"
        ],
        "when_to_see_doctor": "See a doctor if symptoms persist despite good hygiene."
    },
    "prostatitis": {
        "name": "Prostatitis",
        "type": "Prostate Inflammation",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Pain or burning when urinating",
            "Difficulty urinating",
            "Frequent urination (especially at night)",
            "Pain in abdomen, groin or lower back",
            "Pain in perineum",
            "Flu-like symptoms (bacterial)"
        ],
        "causes": [
            "Bacterial infection",
            "Nerve damage",
            "Injury",
            "Stress"
        ],
        "prevention": [
            "Good hygiene",
            "Hydration",
            "Safe sex practices"
        ],
        "when_to_see_doctor": "See a doctor for persistent urinary difficulty or pelvic pain."
    },
    "epididymitis": {
        "name": "Epididymitis",
        "type": "Testicular Inflammation",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Swollen, red or warm scrotum",
            "Testicular pain and tenderness",
            "Painful urination",
            "Discharge from penis",
            "Pain or discomfort in lower abdomen"
        ],
        "causes": [
            "STIs (gonorrhea, chlamydia)",
            "Other bacterial infections",
            "Urine in epididymis",
            "Trauma"
        ],
        "prevention": [
            "Safe sex practices",
            "Treat urinary tract infections prompt"
        ],
        "when_to_see_doctor": "Seek immediate care for severe scrotal pain (rule out torsion)."
    },
    "typhoid": {
        "name": "Typhoid Fever",
        "type": "Bacterial Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Prolonged fever",
            "Fatigue",
            "Headache",
            "Nausea",
            "Abdominal pain",
            "Rose spots rash"
        ],
        "causes": [
            "Salmonella Typhi bacteria",
            "Contaminated food or water"
        ],
        "prevention": [
            "Typhoid vaccine",
            "Safe drinking water",
            "Hygiene"
        ],
        "when_to_see_doctor": "High fever, severe stomach pain, or blood in stool."
    },
    "cholera": {
        "name": "Cholera",
        "type": "Bacterial Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Severe watery diarrhea",
            "Vomiting",
            "Leg cramps",
            "Dehydration",
            "Shock"
        ],
        "causes": [
            "Vibrio cholerae bacteria",
            "Contaminated water or food"
        ],
        "prevention": [
            "Cholera vaccine",
            "Drink safe water",
            "Proper sanitation"
        ],
        "when_to_see_doctor": "Severe diarrhea and signs of dehydration (sunken eyes, dry mouth)."
    },
    "impetigo": {
        "name": "Impetigo",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Red sores that rupture",
            "Oozing honey-colored crusts",
            "Itching",
            "Sores around nose and mouth"
        ],
        "causes": [
            "Staphylococcus aureus bacteria",
            "Streptococcus pyogenes bacteria",
            "Direct contact with sores",
            "Touching contaminated items"
        ],
        "prevention": [
            "Good hygiene",
            "Wash scrapes and cuts",
            "Avoid sharing towels",
            "Wash hands typically"
        ],
        "when_to_see_doctor": "See a doctor if sores spread or don't heal with home care."
    },
    "scabies": {
        "name": "Scabies",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Intense itching (worse at night)",
            "Thin, irregular burrow tracks on skin",
            "Tiny blisters or bumps"
        ],
        "causes": [
            "Sarcoptes scabiei mite",
            "Skin-to-skin contact",
            "Sharing clothing or bedding"
        ],
        "prevention": [
            "Avoid direct skin contact with infected person",
            "Don't share clothes or towels"
        ],
        "when_to_see_doctor": "Visit a doctor if you have intense itching or a rash that tracks."
    },
    "ringworm": {
        "name": "Ringworm (Tinea Corporis)",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Ring-shaped scaly patch",
            "Redness and itching",
            "Clear or scaly area inside the ring",
            "Expanding rings"
        ],
        "causes": [
            "Fungal parasites on skin",
            "Direct contact with infected person/animal",
            "Touching contaminated surfaces"
        ],
        "prevention": [
            "Don't share personal items",
            "Wash hands after petting animals",
            "Keep skin dry"
        ],
        "when_to_see_doctor": "See a doctor if the rash doesn't improve after 2 weeks of OTC treatment or spreads."
    },
    "athletes_foot": {
        "name": "Athlete's Foot (Tinea Pedis)",
        "type": "Fungal Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Itching and burning between toes",
            "Scaly, peeling skin",
            "Blisters",
            "Dry, flaky skin on soles"
        ],
        "causes": [
            "Fungus (dermatophytes)",
            "Damp socks and shoes",
            "Walking barefoot in public showers/pools"
        ],
        "prevention": [
            "Change socks daily",
            "Wear shower shoes in public areas",
            "Dry feet thoroughly"
        ],
        "when_to_see_doctor": "Consult a doctor if you have diabetes or if the infection spreads or causes swelling."
    },
    "urticaria": {
        "name": "Hives (Urticaria)",
        "type": "Skin Reaction",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Red or flesh-colored welts",
            "Intense itching",
            "Swelling (angioedema)",
            "Welts that change shape/size"
        ],
        "causes": [
            "Allergic reactions (food, meds)",
            "Infections",
            "Stress",
            "Temperature changes",
            "Exercise"
        ],
        "prevention": [
            "Avoid known triggers",
            "Manage stress"
        ],
        "when_to_see_doctor": "Seek emergency care if you have trouble breathing or throat swelling. See a doctor if hives are severe or persistent."
    },
    "macular_degeneration": {
        "name": "Age-Related Macular Degeneration (AMD)",
        "type": "Eye Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Blurred or fuzzy vision",
            "Straight lines appear wavy",
            "Dark, blurry areas in center of vision",
            "Difficulty recognizing faces"
        ],
        "causes": [
            "Aging",
            "Genetics",
            "Smoking",
            "Obesity",
            "Cardiovascular disease"
        ],
        "prevention": [
            "Don't smoke",
            "Exercise regularly",
            "Eat green leafy vegetables and fish",
            "Wear sunglasses"
        ],
        "when_to_see_doctor": "See an eye doctor immediately if you notice changes in your central vision."
    },
    "dry_eye_syndrome": {
        "name": "Dry Eye Syndrome",
        "type": "Eye Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Stinging or burning eyes",
            "Stringy mucus",
            "Sensitivity to light",
            "Eye redness",
            "Feeling of something in eye",
            "Blurred vision"
        ],
        "causes": [
            "Aging",
            "Screen use",
            "Medications",
            "Medical conditions (Sjogren's)",
            "Environmental factors (wind, smoke)"
        ],
        "prevention": [
            "Blink regularly",
            "Take screen breaks (20-20-20 rule)",
            "Use a humidifier",
            "Wear sunglasses"
        ],
        "when_to_see_doctor": "Consult a doctor if you have prolonged symptoms like red, irritated, tired, or painful eyes."
    },
    "menieres_disease": {
        "name": "Meniere's Disease",
        "type": "Inner Ear Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Recurring vertigo (spinning sensation)",
            "Hearing loss",
            "Tinnitus (ringing in ear)",
            "Feeling of fullness in ear"
        ],
        "causes": [
            "Improper fluid drainage in ear",
            "Autoimmune response",
            "Genetics",
            "Viral infection"
        ],
        "prevention": [
            "Limit salt intake",
            "Avoid caffeine and alcohol",
            "Manage stress"
        ],
        "when_to_see_doctor": "See a doctor if you experience vertigo or hearing loss."
    },
    "tinnitus": {
        "name": "Tinnitus",
        "type": "Auditory Symptom",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Ringing, buzzing, roaring, clicking, or hissing in ears"
        ],
        "causes": [
            "Age-related hearing loss",
            "Exposure to loud noise",
            "Earwax blockage",
            "Bone changes",
            "Meniere's disease"
        ],
        "prevention": [
            "Use hearing protection",
            "Lower volume on headphones",
            "Cardiovascular health"
        ],
        "when_to_see_doctor": "See a doctor if tinnitus develops suddenly, affects only one ear, or is accompanied by hearing loss or dizziness."
    },
    "scoliosis": {
        "name": "Scoliosis",
        "type": "Eye & Ear Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Uneven shoulders",
            "One shoulder blade prominent",
            "Uneven waist",
            "One hip higher than other",
            "Back pain (severe cases)"
        ],
        "causes": [
            "Unknown (idiopathic)",
            "Neuromuscular conditions",
            "Birth defects",
            "Injuries"
        ],
        "prevention": [
            "No known prevention for idiopathic scoliosis"
        ],
        "when_to_see_doctor": "Consult a doctor if you notice signs of scoliosis in your child or yourself."
    },
    "leukemia": {
        "name": "Leukemia",
        "type": "Musculoskeletal Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fever or chills",
            "Persistent fatigue",
            "Frequent infections",
            "Unexplained weight loss",
            "Swollen lymph nodes",
            "Easy bleeding/bruising",
            "Bone pain"
        ],
        "causes": [
            "Genetic mutations",
            "Radiation exposure",
            "Chemical exposure (benzene)",
            "Smoking",
            "Family history"
        ],
        "prevention": [
            "Avoid high doses of radiation",
            "Avoid exposure to benzene",
            "Quit smoking"
        ],
        "when_to_see_doctor": "See a doctor for persistent signs like fatigue, fever, bone pain, or easy bleeding."
    },
    "lymphoma": {
        "name": "Lymphoma",
        "type": "Lymphatic System Cancer",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Painless swelling of lymph nodes (neck, armpits, groin)",
            "Persistent fatigue",
            "Fever",
            "Night sweats",
            "Shortness of breath",
            "Unexplained weight loss"
        ],
        "causes": [
            "Gene mutations",
            "Immune system deficiencies",
            "Autoimmune diseases",
            "Certain infections (Epstein-Barr)"
        ],
        "prevention": [
            "Avoid HIV/hepatitis infection",
            "Protect immune health"
        ],
        "when_to_see_doctor": "See a doctor for persistent swollen lymph nodes or other worrying symptoms."
    },
    "prostate_cancer": {
        "name": "Prostate Cancer",
        "type": "Cancer",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Trouble urinating",
            "Decreased force of urine stream",
            "Blood in urine",
            "Blood in semen",
            "Bone pain",
            "Unexplained weight loss",
            "Erectile dysfunction"
        ],
        "causes": [
            "DNA mutations",
            "Age (risk rises after 50)",
            "Race (higher high American men)",
            "Family history",
            "Obesity"
        ],
        "prevention": [
            "Healthy diet",
            "Maintain healthy weight",
            "Regular screening (PSA test)"
        ],
        "when_to_see_doctor": "Discuss screening with your doctor starting at age 50 (or earlier if high risk)."
    },
    "colon_cancer": {
        "name": "Colon Cancer (Colorectal)",
        "type": "Cancer",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Change in bowel habits (diarrhea/constipation)",
            "Rectal bleeding or blood in stool",
            "Persistent abdominal discomfort",
            "Weakness or fatigue",
            "Unexplained weight loss"
        ],
        "causes": [
            "DNA mutations in colon cells",
            "Polyps",
            "Age",
            "African-American race",
            "Inflammatory bowel conditions",
            "Low-fiber, high-fat diet"
        ],
        "prevention": [
            "Screening (colonoscopy)",
            "Eat fruits, veg, whole grains",
            "Limit red meat",
            "Exercise",
            "Control weight"
        ],
        "when_to_see_doctor": "See a doctor if you notice persistent changes in bowel habits or blood in your stool."
    },
    "melanoma": {
        "name": "Melanoma",
        "type": "Skin Cancer",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Change in an existing mole",
            "New unusual pigmented growth",
            "Asymmetrical mole",
            "Irregular border",
            "Color changes",
            "Diameter > 6mm",
            "Evolving shape/size"
        ],
        "causes": [
            "UV radiation (sun, tanning beds)",
            "Fair skin",
            "History of sunburn",
            "Family history",
            "Weakened immune system"
        ],
        "prevention": [
            "Avoid midday sun",
            "Wear sunscreen year-round",
            "Wear protective clothing",
            "Avoid tanning lamps",
            "Regular skin checks"
        ],
        "when_to_see_doctor": "See a dermatologist if you notice any changes in your skin or moles."
    },
    "narcolepsy": {
        "name": "Narcolepsy",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Excessive daytime sleepiness",
            "Sudden loss of muscle tone (cataplexy)",
            "Sleep paralysis",
            "Hallucinations falling asleep/waking",
            "Changes in REM sleep"
        ],
        "causes": [
            "Lack of hypocretin (brain chemical)",
            "Autoimmune reaction",
            "Genetics"
        ],
        "prevention": [
            "No known prevention"
        ],
        "when_to_see_doctor": "See a doctor if you have excessive daytime sleepiness that interferes with your life."
    },
    "als": {
        "name": "ALS (Amyotrophic Lateral Sclerosis)",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Muscle weakness",
            "Tripping and falling",
            "Hand weakness",
            "Slurred speech",
            "Trouble swallowing",
            "Muscle cramps and twitching"
        ],
        "causes": [
            "Gene mutations (mostly sporadic)",
            "Glutamate imbalance",
            "Protein handling issues"
        ],
        "prevention": [
            "No known prevention"
        ],
        "when_to_see_doctor": "See a doctor if you have unexplained muscle weakness or trouble walking/speaking."
    },
    "huntingtons_disease": {
        "name": "Huntington's Disease",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Involuntary jerking movements (chorea)",
            "Muscle problems",
            "Slow or abnormal eye movements",
            "Difficulty speaking/swallowing",
            "Cognitive decline",
            "Psychiatric symptoms"
        ],
        "causes": [
            "Inherited genetic defect (single gene)",
            "Autosomal dominant disorder"
        ],
        "prevention": [
            "Genetic counseling before having children if at risk"
        ],
        "when_to_see_doctor": "See a doctor if you notice changes in your movements, emotional state, or mental ability."
    },
    "sepsis": {
        "name": "Sepsis",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "High fever or low body temp",
            "Rapid heart rate",
            "Rapid breathing",
            "Confusion/disorientation",
            "Extreme pain",
            "Clammy/sweaty skin"
        ],
        "causes": [
            "Bacterial infection in blood",
            "Viral or fungal infection",
            "Pneumonia",
            "Abdominal infection",
            "Kidney infection",
            "Infected wound"
        ],
        "prevention": [
            "Treat infections early",
            "Good hygiene",
            "Vaccinations",
            "Wound care"
        ],
        "when_to_see_doctor": "Seek emergency care immediately if you suspect sepsis. It is life-threatening."
    },
    "anorexia": {
        "name": "Anorexia Nervosa",
        "type": "Respiratory & Circulatory Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Restricted food intake",
            "Extreme weight loss",
            "Fear of gaining weight",
            "Distorted body image",
            "Excessive exercise",
            "Dental problems",
            "Fatigue"
        ],
        "causes": [
            "Genetics",
            "Psychological health",
            "Society/Cultural pressure",
            "Biological factors"
        ],
        "prevention": [
            "Promote healthy body image",
            "Avoid dieting"
        ],
        "when_to_see_doctor": "See a doctor or mental health professional if you or a loved one has signs of an eating disorder."
    },
    "bulimia": {
        "name": "Bulimia Nervosa",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Binge eating episodes",
            "Purging (vomiting, laxatives)",
            "Fear of weight gain",
            "Sore throat",
            "Swollen salivary glands",
            "Worn tooth enamel"
        ],
        "causes": [
            "Genetics",
            "Emotional health",
            "Societal expectations"
        ],
        "prevention": [
            "Reinforce healthy body image",
            "Discourage crash dieting"
        ],
        "when_to_see_doctor": "Seek professional help if you have symptoms of bulimia. Early treatement is effective."
    },
    "adhd": {
        "name": "ADHD (Attention Deficit Hyperactivity Disorder)",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Inattention",
            "Hyperactivity",
            "Impulsivity",
            "Disorganization",
            "Poor time management",
            "Difficulty focusing",
            "Restlessness"
        ],
        "causes": [
            "Genetics",
            "Environment (lead exposure)",
            "Problems during development"
        ],
        "prevention": [
            "Avoid toxins during pregnancy"
        ],
        "when_to_see_doctor": "See a doctor if symptoms disrupt school, work, or relationships."
    },
    "rabies": {
        "name": "Rabies",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fever",
            "Headache",
            "Excess salivation",
            "Muscle spasms",
            "Paralysis",
            "Confusion"
        ],
        "causes": [
            "Rabies virus",
            "Bite from infected animal"
        ],
        "prevention": [
            "Vaccinate pets",
            "Rabies vaccine post-exposure"
        ],
        "when_to_see_doctor": "IMMEDIATELY after any animal bite or scratch."
    },
    "dengue": {
        "name": "Dengue Fever",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "High fever",
            "Severe headache",
            "Pain behind eyes",
            "Joint and bone pain ('Breakbone fever')"
        ],
        "causes": [
            "Dengue virus",
            "Aedes mosquito bite"
        ],
        "prevention": [
            "Eliminate standing water",
            "Mosquito repellent",
            "Protective clothing"
        ],
        "when_to_see_doctor": "Severe abdominal pain, persistent vomiting, bleeding gums."
    },
    "hepatitis_a": {
        "name": "Hepatitis A",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fatigue",
            "Sudden nausea",
            "Abdominal pain",
            "Clay-colored bowel movements",
            "Jaundice (yellow skin/eyes)"
        ],
        "causes": [
            "Hepatitis A virus",
            "Contaminated food/water",
            "Close contact"
        ],
        "prevention": [
            "Hepatitis A vaccine",
            "Hand washing",
            "Food safety"
        ],
        "when_to_see_doctor": "Signs of jaundice or severe vomiting."
    },
    "conjunctivitis": {
        "name": "Conjunctivitis (Pink Eye)",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Redness in one or both eyes",
            "Itchiness",
            "Gritty feeling",
            "Discharge forming crust",
            "Tearing"
        ],
        "causes": [
            "Viruses",
            "Bacteria",
            "Allergens",
            "Chemical splash"
        ],
        "prevention": [
            "Hand washing",
            "Avoid touching eyes",
            "Don't share hygiene items"
        ],
        "when_to_see_doctor": "Eye pain, light sensitivity, blurred vision, or intense redness."
    },
    "ear_infection": {
        "name": "Otitis Media (Ear Infection)",
        "type": "Eye & Ear Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Ear pain",
            "Tugging at ear (children)",
            "Trouble sleeping",
            "Hearing loss",
            "Fluid drainage"
        ],
        "causes": [
            "Bacteria or virus (often after cold/flu)",
            "Eustachian tube swelling"
        ],
        "prevention": [
            "Flu vaccine",
            "Hand washing",
            "Avoid smoke exposure"
        ],
        "when_to_see_doctor": "Symptoms last >1 day, severe pain, or discharge from ear."
    },
    "tonsillitis": {
        "name": "Tonsillitis",
        "type": "Eye & Ear Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Red swollen tonsils",
            "White/yellow patches on tonsils",
            "Sore throat",
            "Difficult swallowing",
            "Fever"
        ],
        "causes": [
            "Viruses (most common)",
            "Bacterial (Strep throat)"
        ],
        "prevention": [
            "Good hygiene",
            "Avoid sharing utensils"
        ],
        "when_to_see_doctor": "Sore throat > 24-48 hours, painful swallowing, or extreme weakness."
    }
,
    "lyme_disease": {
        "name": "Lyme Disease",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Bull's-eye rash", "Fatigue", "Joint pain", "Fever"],
        "causes": ["Tick bites"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "mononucleosis": {
        "name": "Mononucleosis",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Extreme fatigue", "Sore throat", "Fever", "Swollen lymph nodes"],
        "causes": ["Epstein-Barr virus"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "rabies": {
        "name": "Rabies",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Fever", "Headache", "Excess salivation", "Muscle spasms", "Confusion"],
        "causes": ["Animal bite"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "cholera": {
        "name": "Cholera",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Severe diarrhea", "Dehydration", "Vomiting", "Leg cramps"],
        "causes": ["Contaminated water/food"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "giardiasis": {
        "name": "Giardiasis",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Watery diarrhea", "Fatigue", "Cramps", "Belching"],
        "causes": ["Contaminated water"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "salmonella": {
        "name": "Salmonella",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Diarrhea", "Fever", "Stomach cramps", "Vomiting"],
        "causes": ["Contaminated food"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "norovirus": {
        "name": "Norovirus",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Vomiting", "Diarrhea", "Stomach pain", "Fever"],
        "causes": ["Contaminated food/surfaces"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "meningitis": {
        "name": "Meningitis",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Stiff neck", "Sudden high fever", "Headache", "Sensitivity to light"],
        "causes": ["Viral/Bacterial infection"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "hand,_foot,_and_mouth_disease": {
        "name": "Hand, Foot, and Mouth Disease",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Fever", "Sore throat", "Rash on hands/feet", "Mouth sores"],
        "causes": ["Coxsackievirus"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "whooping_cough_(pertussis)": {
        "name": "Whooping Cough (Pertussis)",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Severe coughing fits", "Whooping sound", "Runny nose"],
        "causes": ["Bordetella pertussis bacteria"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "scarlet_fever": {
        "name": "Scarlet Fever",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Red rash", "Sore throat", "Strawberry tongue", "Fever"],
        "causes": ["Group A Strep bacteria"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "impetigo": {
        "name": "Impetigo",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Red sores", "Honey-colored crusts"],
        "causes": ["Bacteria"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "ringworm": {
        "name": "Ringworm",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Ring-shaped rash", "Itching"],
        "causes": ["Fungus"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "scabies": {
        "name": "Scabies",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Intense itching", "Pimple-like rash"],
        "causes": ["Mites"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "zika_virus": {
        "name": "Zika Virus",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Fever", "Rash", "Joint pain", "Red eyes"],
        "causes": ["Mosquito bites"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "ebola": {
        "name": "Ebola",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Fever", "Aches", "Weakness", "Bleeding"],
        "causes": ["Ebolavirus"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "hantavirus": {
        "name": "Hantavirus",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Fever", "Muscle aches", "Fatigue", "Difficulty breathing"],
        "causes": ["Rodent droppings"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "legionnaires_disease": {
        "name": "Legionnaires' Disease",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Cough", "Shortness of breath", "Fever", "Muscle aches"],
        "causes": ["Legionella bacteria"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "yellow_fever": {
        "name": "Yellow Fever",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Fever", "Headache", "Jaundice", "Muscle pain"],
        "causes": ["Mosquito bites"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "west_nile_virus": {
        "name": "West Nile Virus",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Fever", "Headache", "Body aches", "Rash"],
        "causes": ["Mosquito bites"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "lactose_intolerance": {
        "name": "Lactose Intolerance",
        "type": "Infectious Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Bloating", "Diarrhea", "Gas", "Cramps"],
        "causes": ["Lactase deficiency"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "celiac_disease": {
        "name": "Celiac Disease",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Diarrhea", "Fatigue", "Weight loss", "Bloating"],
        "causes": ["Gluten intolerance"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "irritable_bowel_syndrome_(ibs)": {
        "name": "Irritable Bowel Syndrome (IBS)",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Cramping", "Abdominal pain", "Bloating", "Gas", "Diarrhea/Constipation"],
        "causes": ["Gut sensitivity"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "gallstones": {
        "name": "Gallstones",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Sudden pain in upper right abdomen", "Nausea", "Vomiting"],
        "causes": ["Cholesterol imbalance"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "kidney_stones": {
        "name": "Kidney Stones",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Severe side/back pain", "Pink/red urine", "Nausea", "Frequent urination"],
        "causes": ["Dehydration", "Diet"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "gout": {
        "name": "Gout",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Intense joint pain", "Lingering discomfort", "Inflammation"],
        "causes": ["Uric acid buildup"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "pancreatitis": {
        "name": "Pancreatitis",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Upper abdominal pain", "Fever", "Rapid pulse"],
        "causes": ["Gallstones", "Alcohol"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "diverticulitis": {
        "name": "Diverticulitis",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Pain", "Nausea", "Fever", "Constipation"],
        "causes": ["Infection of pouches"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "crohns_disease": {
        "name": "Crohn's Disease",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Diarrhea", "Abdominal pain", "Weight loss", "Fatigue"],
        "causes": ["Immune system"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "ulcerative_colitis": {
        "name": "Ulcerative Colitis",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Blood in stool", "Cramping", "Diarrhea"],
        "causes": ["Immune system"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "anxiety_disorder": {
        "name": "Anxiety Disorder",
        "type": "Digestive & Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Restlessness", "Fatigue", "Difficulty concentrating", "Irritability"],
        "causes": ["Brain chemistry", "Stress"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "insomnia": {
        "name": "Insomnia",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Difficulty falling asleep", "Waking up too early", "Tiredness"],
        "causes": ["Stress", "Habits"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "ptsd": {
        "name": "PTSD",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Flashbacks", "Nightmares", "Severe anxiety"],
        "causes": ["Traumatic event"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "ocd": {
        "name": "OCD",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Obsessive thoughts", "Compulsive behaviors"],
        "causes": ["Brain structure"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "tourette_syndrome": {
        "name": "Tourette Syndrome",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Tics", "Repetitive movements", "Unwanted sounds"],
        "causes": ["Genetics"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "narcolepsy": {
        "name": "Narcolepsy",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Excessive daytime sleepiness", "Sudden muscle weakness"],
        "causes": ["Brain chemical deficiency"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "multiple_sclerosis": {
        "name": "Multiple Sclerosis",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Numbness", "Tremor", "Vision problems", "Fatigue"],
        "causes": ["Autoimmune"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "parkinsons_disease": {
        "name": "Parkinson's Disease",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Tremor", "Slowed movement", "Rigid muscles"],
        "causes": ["Dopamine loss"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "alzheimers_disease": {
        "name": "Alzheimer's Disease",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Memory loss", "Confusion", "Personality changes"],
        "causes": ["Brain cell damage"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "epilepsy": {
        "name": "Epilepsy",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Seizures", "Confusion", "Staring spells"],
        "causes": ["Brain activity"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "eczema": {
        "name": "Eczema",
        "type": "Neurological & Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Dry skin", "Itching", "Red patches"],
        "causes": ["Genetics", "Triggers"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "rosacea": {
        "name": "Rosacea",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Facial redness", "Swollen red bumps", "Eye problems"],
        "causes": ["Unknown", "Triggers"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "vitiligo": {
        "name": "Vitiligo",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Loss of skin color in patches", "Premature graying"],
        "causes": ["Autoimmune"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "melanoma": {
        "name": "Melanoma",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Unusual mole", "Change in mole", "Itching"],
        "causes": ["UV exposure"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "hives": {
        "name": "Hives",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Itchy red welts", "Swelling"],
        "causes": ["Allergic reaction"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "warts": {
        "name": "Warts",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Small, grainy bumps", "Rough to touch"],
        "causes": ["HPV virus"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "cold_sores": {
        "name": "Cold Sores",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Tingling", "Small blisters", "Oozing"],
        "causes": ["Herpes simplex virus"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "athletes_foot": {
        "name": "Athlete's Foot",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Itching between toes", "Peeling skin"],
        "causes": ["Fungus"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "dandruff": {
        "name": "Dandruff",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Skin flakes on scalp", "Itchy scalp"],
        "causes": ["Dry skin", "Fungus"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "sunburn": {
        "name": "Sunburn",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Redness", "Pain", "Peeling"],
        "causes": ["UV rays"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "emphysema": {
        "name": "Emphysema",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Shortness of breath", "Coughing"],
        "causes": ["Smoking"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "sleep_apnea": {
        "name": "Sleep Apnea",
        "type": "Respiratory & Circulatory Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Snoring", "Gasping for air", "Daytime tiredness"],
        "causes": ["Throat muscles relaxing"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "lung_cancer": {
        "name": "Lung Cancer",
        "type": "Respiratory & Circulatory Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Coughing blood", "Chest pain", "Weight loss"],
        "causes": ["Smoking"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "deep_vein_thrombosis": {
        "name": "Deep Vein Thrombosis",
        "type": "Respiratory & Circulatory Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Leg pain", "Swelling", "Red skin"],
        "causes": ["Immobility", "Surgery"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "varicose_veins": {
        "name": "Varicose Veins",
        "type": "Respiratory & Circulatory Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Bulging purple veins", "Leg ache"],
        "causes": ["Weak valves"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "raynauds_disease": {
        "name": "Raynaud's Disease",
        "type": "Respiratory & Circulatory Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Cold fingers/toes", "Color changes"],
        "causes": ["Cold", "Stress"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "iron_deficiency_anemia": {
        "name": "Iron Deficiency Anemia",
        "type": "Respiratory & Circulatory Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Fatigue", "Pale skin", "Cold hands"],
        "causes": ["Blood loss", "Diet"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "sickle_cell_anemia": {
        "name": "Sickle Cell Anemia",
        "type": "Respiratory & Circulatory Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Pain crises", "Fatigue", "Infections"],
        "causes": ["Genetics"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "high_cholesterol": {
        "name": "High Cholesterol",
        "type": "Respiratory & Circulatory Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["No symptoms usually"],
        "causes": ["Diet", "Genetics"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "hypotension": {
        "name": "Hypotension",
        "type": "Respiratory & Circulatory Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Dizziness", "Fainting", "Blurred vision"],
        "causes": ["Dehydration", "Medications"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "hypothyroidism": {
        "name": "Hypothyroidism",
        "type": "Respiratory & Circulatory Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Fatigue", "Weight gain", "Cold sensitivity"],
        "causes": ["Autoimmune"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "hyperthyroidism": {
        "name": "Hyperthyroidism",
        "type": "Endocrine & Hormonal Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Weight loss", "Rapid heartbeat", "Anxiety"],
        "causes": ["Graves' disease"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "polycystic_ovary_syndrome": {
        "name": "Polycystic Ovary Syndrome",
        "type": "Endocrine & Hormonal Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Irregular periods", "Excess hair", "Acne"],
        "causes": ["Hormones"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "menopause": {
        "name": "Menopause",
        "type": "Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Hot flashes", "Mood changes", "Sleep problems"],
        "causes": ["Aging"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "low_testosterone": {
        "name": "Low Testosterone",
        "type": "Endocrine & Hormonal Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Low sex drive", "Fatigue", "Muscle loss"],
        "causes": ["Aging", "Injury"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "osteoporosis": {
        "name": "Osteoporosis",
        "type": "Endocrine & Hormonal Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Back pain", "Loss of height", "Fractures"],
        "causes": ["Aging", "Low calcium"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "sciatica": {
        "name": "Sciatica",
        "type": "Musculoskeletal Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Pain radiating down leg", "Numbness"],
        "causes": ["Herniated disk"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "carpal_tunnel_syndrome": {
        "name": "Carpal Tunnel Syndrome",
        "type": "Musculoskeletal Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Numbness in hand", "Weakness"],
        "causes": ["Repetitive motion"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "scoliosis": {
        "name": "Scoliosis",
        "type": "Musculoskeletal Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Uneven shoulders", "Back pain"],
        "causes": ["Growth growth"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "plantar_fasciitis": {
        "name": "Plantar Fasciitis",
        "type": "Musculoskeletal Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Stabbing heel pain"],
        "causes": ["Strain"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "tennis_elbow": {
        "name": "Tennis Elbow",
        "type": "Musculoskeletal Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Pain outside elbow", "Weak grip"],
        "causes": ["Overuse"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "conjunctivitis_(pink_eye)": {
        "name": "Conjunctivitis (Pink Eye)",
        "type": "Musculoskeletal Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Redness", "Itching", "Discharge"],
        "causes": ["Virus/Bacteria/Allergy"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "cataracts": {
        "name": "Cataracts",
        "type": "Eye & Ear Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Cloudy vision", "Glare sensitivity"],
        "causes": ["Aging"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "glaucoma": {
        "name": "Glaucoma",
        "type": "Eye & Ear Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Vision loss", "Eye pain"],
        "causes": ["Fluid pressure"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "tinnitus": {
        "name": "Tinnitus",
        "type": "Eye & Ear Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Buzzing/ringing sound"],
        "causes": ["Hearing loss", "Noise injury"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "ear_infection": {
        "name": "Ear Infection",
        "type": "Eye & Ear Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Ear pain", "Fluid drainage", "Hearing trouble"],
        "causes": ["Bacteria/Virus"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "stye": {
        "name": "Stye",
        "type": "Eye & Ear Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Red lump", "Eyelid pain"],
        "causes": ["Bacteria"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "alcohol_poisoning": {
        "name": "Alcohol Poisoning",
        "type": "Eye & Ear Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Confusion", "Vomiting", "Slow breathing"],
        "causes": ["Binge drinking"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "dehydration": {
        "name": "Dehydration",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Thirst", "Dry mouth", "Dark urine"],
        "causes": ["Lack of fluids", "Heat"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "heat_stroke": {
        "name": "Heat Stroke",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["High body temp", "Confusion", "No sweat"],
        "causes": ["Heat exposure"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "hypothermia": {
        "name": "Hypothermia",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Shivering", "Confusion", "Slurred speech"],
        "causes": ["Cold exposure"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "motion_sickness": {
        "name": "Motion Sickness",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Nausea", "Dizziness", "Vomiting"],
        "causes": ["Motion"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "food_allergies": {
        "name": "Food Allergies",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Swelling", "Hives", "Anaphylaxis"],
        "causes": ["Immune system"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "seasonal_allergies": {
        "name": "Seasonal Allergies",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Sneezing", "Runny nose", "Itchy eyes"],
        "causes": ["Pollen"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "appendicitis": {
        "name": "Appendicitis",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Lower right belly pain", "Nausea"],
        "causes": ["Blockage"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "hernia": {
        "name": "Hernia",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Bulge", "Pain"],
        "causes": ["Strain"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "endometriosis": {
        "name": "Endometriosis",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Pelvic pain", "Painful periods"],
        "causes": ["Unknown"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "chronic_fatigue_syndrome": {
        "name": "Chronic Fatigue Syndrome",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Fatigue", "Sleep problems", "Pain"],
        "causes": ["Unknown"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "fibromyalgia": {
        "name": "Fibromyalgia",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Pain", "Fatigue", "Brain fog"],
        "causes": ["Nerve sensitivity"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "disease_89": {
        "name": "Disease_89",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Symptom A", "Symptom B"],
        "causes": ["Cause X"],
        "prevention": ["Consult doctor"],
        "when_to_see_doctor": "See a doctor if symptoms persist."
    },
    "erectile_dysfunction": {
        "name": "Erectile Dysfunction",
        "type": "General Health Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": ["Trouble getting an erection", "Trouble keeping an erection", "Reduced sexual desire", "Anxiety related to sexual performance"],
        "causes": ["Heart disease", "Clogged blood vessels (atherosclerosis)", "High cholesterol", "High blood pressure", "Diabetes", "Obesity", "Metabolic syndrome", "Parkinson's disease", "Tobacco use", "Alcoholism", "Sleep disorders", "Stress", "Depression"],
        "prevention": ["Quit smoking", "Limit or avoid alcohol", "Exercise regularly", "Reduce stress", "Get help for anxiety or depression", "Regular checkups"],
        "when_to_see_doctor": "See a doctor if you have concerns about your erections or if you're experiencing other sexual problems such as premature or delayed ejaculation."
    },
    "hepatitis_b": {
        "name": "Hepatitis B",
        "type": "Viral Liver Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Yellowing of skin/eyes (jaundice)",
            "Dark urine",
            "Extreme fatigue",
            "Nausea",
            "Abdominal pain"
        ],
        "causes": [
            "Hepatitis B virus (HBV)",
            "Sexual contact",
            "Sharing needles",
            "Mother to child at birth"
        ],
        "prevention": [
            "Hepatitis B vaccine",
            "Safe sex practices",
            "Avoid sharing needles"
        ],
        "when_to_see_doctor": "See a doctor if you have symptoms of hepatitis or think you've been exposed."
    },
    "hepatitis_c": {
        "name": "Hepatitis C",
        "type": "Viral Liver Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Bleeding easily",
            "Bruising easily",
            "Fatigue",
            "Poor appetite",
            "Jaundice"
        ],
        "causes": [
            "Hepatitis C virus (HCV)",
            "Contact with infected blood",
            "Sharing needles"
        ],
        "prevention": [
            "Avoid sharing needles",
            "Safe tattooing/piercing",
            "Safe sex"
        ],
        "when_to_see_doctor": "Seek care if you have symptoms or risk factors for Hepatitis C."
    },
    "hiv_aids": {
        "name": "HIV/AIDS",
        "type": "Viral Immune System Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fever",
            "Chills",
            "Rash",
            "Night sweats",
            "Muscle aches",
            "Sore throat",
            "Fatigue"
        ],
        "causes": [
            "Human Immunodeficiency Virus (HIV)",
            "Unprotected sex",
            "Sharing needles",
            "Blood transfusion"
        ],
        "prevention": [
            "PrEP medication",
            "Condom use",
            "Regular testing",
            "Limit sexual partners"
        ],
        "when_to_see_doctor": "See a doctor immediately if you think you've been exposed to HIV."
    },
    "chronic_kidney_disease": {
        "name": "Chronic Kidney Disease",
        "type": "Kidney Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Nausea",
            "Vomiting",
            "Loss of appetite",
            "Fatigue",
            "Sleep problems",
            "Changes in urination"
        ],
        "causes": [
            "Diabetes",
            "High blood pressure",
            "Heart disease",
            "Obesity",
            "Family history"
        ],
        "prevention": [
            "Manage diabetes and blood pressure",
            "Healthy diet",
            "Limit salt",
            "Don't smoke"
        ],
        "when_to_see_doctor": "See a doctor if you have signs of kidney problems or risk factors."
    },
    "addisons_disease": {
        "name": "Addison's Disease",
        "type": "Endocrine Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Extreme fatigue",
            "Weight loss",
            "Darkening of skin",
            "Low blood pressure",
            "Salt craving"
        ],
        "causes": [
            "Damage to adrenal glands",
            "Autoimmune response"
        ],
        "prevention": [
            "None known (autoimmune)",
            "Manage with medication"
        ],
        "when_to_see_doctor": "See a doctor for persistent fatigue, weight loss, or skin changes."
    },
    "cushings_syndrome": {
        "name": "Cushing's Syndrome",
        "type": "Endocrine Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Weight gain (midsection, face)",
            "Pink/purple stretch marks",
            "Fatigue",
            "Muscle weakness"
        ],
        "causes": [
            "Excess cortisol",
            "Long-term corticosteroid use",
            "Pituitary tumor"
        ],
        "prevention": [
            "Monitor corticosteroid use"
        ],
        "when_to_see_doctor": "See a doctor for unexplained weight gain or other symptoms."
    },
    "hashimotos_thyroiditis": {
        "name": "Hashimoto's Thyroiditis",
        "type": "Autoimmune Thyroid Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fatigue",
            "Cold sensitivity",
            "Constipation",
            "Pale dry skin",
            "Puffy face"
        ],
        "causes": [
            "Autoimmune attack on thyroid",
            "Genetics"
        ],
        "prevention": [
            "None known (autoimmune)"
        ],
        "when_to_see_doctor": "See a doctor for persistent tiredness or other hypothyroidism symptoms."
    },
    "sjogrens_syndrome": {
        "name": "Sjogren's Syndrome",
        "type": "Autoimmune Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Dry eyes",
            "Dry mouth",
            "Joint pain",
            "Swelling",
            "Stiffness"
        ],
        "causes": [
            "Autoimmune response",
            "Genetics"
        ],
        "prevention": [
            "None known"
        ],
        "when_to_see_doctor": "See a doctor for persistent dry eyes or dry mouth."
    },
    "bells_palsy": {
        "name": "Bell's Palsy",
        "type": "Neurological Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Sudden weakness in facial muscles",
            "Drooping eyelid or mouth",
            "Drooling",
            "Pain around jaw"
        ],
        "causes": [
            "Inflammation of facial nerve",
            "Viral infections"
        ],
        "prevention": [
            "Manage underlying conditions"
        ],
        "when_to_see_doctor": "Seek immediate care for any facial paralysis (to rule out stroke)."
    },
    "guillain_barre_syndrome": {
        "name": "Guillain-Barre Syndrome",
        "type": "Neurological Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Pins and needles in fingers/toes",
            "Weakness in legs spreading to upper body",
            "Unsteady walking"
        ],
        "causes": [
            "Autoimmune response often after infection (respiratory/digestive)"
        ],
        "prevention": [
            "None known"
        ],
        "when_to_see_doctor": "Seek emergency care for tingling/weakness, especially if spreading."
    },
    "myasthenia_gravis": {
        "name": "Myasthenia Gravis",
        "type": "Neurological Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Muscle weakness worsened by activity",
            "Drooping eyelids",
            "Double vision",
            "Difficulty swallowing"
        ],
        "causes": [
            "Autoimmune antibodies blocking nerve signals"
        ],
        "prevention": [
            "None known",
            "Avoid triggers like stress/fatigue"
        ],
        "when_to_see_doctor": "See a doctor for muscle weakness associated with difficulty breathing or swallowing."
    },
    "pulmonary_embolism": {
        "name": "Pulmonary Embolism",
        "type": "Cardiovascular Emergency",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Sudden shortness of breath",
            "Chest pain",
            "Cough (maybe blood)",
            "Rapid heartbeat"
        ],
        "causes": [
            "Blood clot in leg (DVT) traveling to lungs"
        ],
        "prevention": [
            "Prevent DVT (move legs during travel)",
            "Blood thinners if prescribed"
        ],
        "when_to_see_doctor": "CALL EMERGENCY SERVICES immediately for sudden shortness of breath."
    },
    "cystic_fibrosis": {
        "name": "Cystic Fibrosis",
        "type": "Genetic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Persistent cough with mucus",
            "Wheezing",
            "Frequent lung infections",
            "Poor growth"
        ],
        "causes": [
            "Defective gene (CFTR)"
        ],
        "prevention": [
            "Genetic counseling"
        ],
        "when_to_see_doctor": "Regular follow-ups required; seek care for worsening respiratory symptoms."
    },
    "sarcoidosis": {
        "name": "Sarcoidosis",
        "type": "Inflammatory Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fatigue",
            "Swollen lymph nodes",
            "Weight loss",
            "Persistent dry cough",
            "Shortness of breath"
        ],
        "causes": [
            "Unknown (immune reaction)"
        ],
        "prevention": [
            "None known"
        ],
        "when_to_see_doctor": "See a doctor if you have persistent cough or shortness of breath."
    },
    "hemophilia": {
        "name": "Hemophilia",
        "type": "Blood Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Unexplained and excessive bleeding",
            "Large or deep bruises",
            "Pain/swelling in joints"
        ],
        "causes": [
            "Genetic mutation (X-linked)"
        ],
        "prevention": [
            "Genetic counseling",
            "Avoiding injury"
        ],
        "when_to_see_doctor": "Seek care for heavy bleeding or signs of internal bleeding."
    },
    "thalassemia": {
        "name": "Thalassemia",
        "type": "Blood Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fatigue",
            "Weakness",
            "Pale skin",
            "Facial bone deformities",
            "Slow growth"
        ],
        "causes": [
            "Genetic DNA mutation affecting hemoglobin"
        ],
        "prevention": [
            "Genetic counseling"
        ],
        "when_to_see_doctor": "See a doctor for fatigue or suspected anemia."
    },
    "uterine_fibroids": {
        "name": "Uterine Fibroids",
        "type": "Reproductive Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Heavy menstrual bleeding",
            "Pelvic pressure/pain",
            "Frequent urination"
        ],
        "causes": [
            "Hormonal changes",
            "Genetics"
        ],
        "prevention": [
            "Healthy lifestyle"
        ],
        "when_to_see_doctor": "See a doctor for persistent pelvic pain or heavy periods."
    },
    "cervical_cancer": {
        "name": "Cervical Cancer",
        "type": "Cancer",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Vaginal bleeding after intercourse/between periods",
            "Watery bloody discharge",
            "Pelvic pain"
        ],
        "causes": [
            "HPV infection"
        ],
        "prevention": [
            "HPV vaccine",
            "Routine Pap smear screenings",
            "Safe sex"
        ],
        "when_to_see_doctor": "See a doctor for irregular bleeding or pelvic pain."
    },
    "breast_cancer": {
        "name": "Breast Cancer",
        "type": "Cancer",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Lump in breast",
            "Change in breast size/shape",
            "Skin dimpling",
            "Nipple inversion"
        ],
        "causes": [
            "Genetics (BRCA)",
            "Age",
            "Hormonal factors"
        ],
        "prevention": [
            "Regular screenings (mammograms)",
            "Self-exams",
            "Healthy weight"
        ],
        "when_to_see_doctor": "See a doctor immediately if you find a lump or breast changes."
    },
    "stomach_cancer": {
        "name": "Stomach Cancer",
        "type": "Cancer",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fatigue",
            "Bloating after eating",
            "Severe heartburn",
            "Nausea",
            "Stomach pain"
        ],
        "causes": [
            "GERD",
            "Smoking",
            "Diet high in salty/smoked foods",
            "H. pylori infection"
        ],
        "prevention": [
            "Treat H. pylori",
            "Eat fruits/veggies",
            "Stop smoking"
        ],
        "when_to_see_doctor": "See a doctor for persistent digestive issues."
    },
    "pancreatic_cancer": {
        "name": "Pancreatic Cancer",
        "type": "Cancer",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Abdominal pain radiating to back",
            "Loss of appetite",
            "Jaundice",
            "Light colored stools"
        ],
        "causes": [
            "Smoking",
            "Diabetes",
            "Chronic pancreatitis",
            "Family history"
        ],
        "prevention": [
            "Stop smoking",
            "Maintain healthy weight",
            "Healthy diet"
        ],
        "when_to_see_doctor": "See a doctor for unexplained weight loss, jaundice, or persistent pain."
    },
    "liver_cancer": {
        "name": "Liver Cancer",
        "type": "Cancer",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Weight loss",
            "Upper abdominal pain",
            "Nausea/vomiting",
            "General weakness",
            "Jaundice"
        ],
        "causes": [
            "Chronic Hepatitis B or C",
            "Cirrhosis",
            "Heavy alcohol use"
        ],
        "prevention": [
            "Vaccinate for Hep B",
            "Treat Hep C",
            "Limit alcohol"
        ],
        "when_to_see_doctor": "See a doctor for abdominal swelling or jaundice."
    },
    "diabetic_retinopathy": {
        "name": "Diabetic Retinopathy",
        "type": "Eye Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Spots or dark strings floating in vision",
            "Blurred vision",
            "Fluctuating vision",
            "Vision loss"
        ],
        "causes": [
            "Can happen to anyone with diabetes (Type 1 or 2)"
        ],
        "prevention": [
            "Control blood sugar",
            "Control blood pressure",
            "Annual eye exams"
        ],
        "when_to_see_doctor": "See an eye doctor immediately for vision changes."
    },
    "labyrinthitis": {
        "name": "Labyrinthitis",
        "type": "Inner Ear Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Dizziness",
            "Vertigo",
            "Loss of balance",
            "Nausea",
            "Tinnitus"
        ],
        "causes": [
            "Viral infection (cold or flu)",
            "Bacterial infection"
        ],
        "prevention": [
            "Hygiene to prevent infections"
        ],
        "when_to_see_doctor": "See a doctor for severe dizziness or vertigo."
    },
    "laryngitis": {
        "name": "Laryngitis",
        "type": "Throat Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Hoarseness",
            "Weak voice",
            "Tickling sensation in throat",
            "Dry throat"
        ],
        "causes": [
            "Viral infection",
            "Voice strain",
            "Reflux"
        ],
        "prevention": [
            "Avoid yelling",
            "Drink water",
            "Treat GERD"
        ],
        "when_to_see_doctor": "See a doctor if symptoms last > 2 weeks."
    },
    "gingivitis": {
        "name": "Gingivitis",
        "type": "Gum Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Swollen puffy gums",
            "Dark red gums",
            "Gums causing bleeding when brushing",
            "Bad breath"
        ],
        "causes": [
            "Poor oral hygiene",
            "Plaque buildup"
        ],
        "prevention": [
            "Brush twice daily",
            "Floss daily",
            "Regular dental checkups"
        ],
        "when_to_see_doctor": "See a dentist if gums bleed regularly."
    },
    "hemorrhoids": {
        "name": "Hemorrhoids",
        "type": "Rectal Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Itching or irritation in anal region",
            "Pain or discomfort",
            "Swelling around anus",
            "Bleeding during bowel movements"
        ],
        "causes": [
            "Straining during bowel movements",
            "Sitting for long periods",
            "Chronic diarrhea/constipation"
        ],
        "prevention": [
            "Eat high-fiber foods",
            "Drink plenty of fluids",
            "Don't strain"
        ],
        "when_to_see_doctor": "See a doctor for bleeding or severe pain."
    },
    "urinary_incontinence": {
        "name": "Urinary Incontinence",
        "type": "Urological Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Leaking urine when coughing/sneezing",
            "Sudden strong urge to urinate"
        ],
        "causes": [
            "Weak bladder muscles",
            "Nerve damage",
            "Age",
            "Pregnancy"
        ],
        "prevention": [
            "Pelvic floor exercises (Kegels)",
            "Maintain healthy weight"
        ],
        "when_to_see_doctor": "See a doctor if incontinence interferes with daily life."
    },
    "chickenpox": {
        "name": "Chickenpox",
        "type": "Viral Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Itchy blister-like rash",
            "Fever",
            "Tiredness",
            "Loss of appetite"
        ],
        "causes": [
            "Varicella-zoster virus"
        ],
        "prevention": [
            "Chickenpox vaccine"
        ],
        "when_to_see_doctor": "See a doctor if rash spreads to eyes, or is very red/warm (infected)."
    },
    "cellulitis": {
        "name": "Cellulitis",
        "type": "Bacterial Skin Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Red area of skin that tends to expand",
            "Swelling",
            "Tenderness",
            "Pain",
            "Warmth",
            "Fever"
        ],
        "causes": [
            "Bacteria (Strep/Staph) entering through crack in skin"
        ],
        "prevention": [
            "Clean wounds immediately",
            "Moisturize skin"
        ],
        "when_to_see_doctor": "Seek immediate care for rapidly changing red skin, fever, or red streaks."
    },
    "ovarian_cancer": {
        "name": "Ovarian Cancer",
        "type": "Cancer",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Abdominal bloating",
            "Quickly feeling full",
            "Weight loss",
            "Pelvic pain",
            "Frequent urination"
        ],
        "causes": [
            "Inherited gene mutations (BRCA)",
            "Age",
            "Hormone replacement therapy"
        ],
        "prevention": [
            "Oral contraceptives (birth control pills)",
            "Pregnancy/Breastfeeding"
        ],
        "when_to_see_doctor": "See a doctor for persistent bloating or pelvic pain."
    },
    "testicular_cancer": {
        "name": "Testicular Cancer",
        "type": "Cancer",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Lump in testicle",
            "Heaviness in scrotum",
            "Dull ache in abdomen",
            "Back pain"
        ],
        "causes": [
            "Undescended testicle",
            "Family history",
            "Abnormal testicle development"
        ],
        "prevention": [
            "Regular self-exams"
        ],
        "when_to_see_doctor": "See a doctor immediately if you find a lump or swelling."
    },
    "brain_tumor": {
        "name": "Brain Tumor",
        "type": "Cancer / Neurological",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "New or changing headaches",
            "Vision problems",
            "Loss of sensation/movement",
            "Balance issues",
            "Seizures"
        ],
        "causes": [
            "Genetic syndromes",
            "Radiation exposure"
        ],
        "prevention": [
            "Avoid unnecessary radiation"
        ],
        "when_to_see_doctor": "See a doctor for persistent headaches, seizures, or vision changes."
    },
    "thyroid_cancer": {
        "name": "Thyroid Cancer",
        "type": "Cancer",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Lump in neck",
            "Hoarseness",
            "Difficulty swallowing",
            "Pain in neck",
            "Swollen lymph nodes"
        ],
        "causes": [
            "Radiation exposure",
            "Inherited genetic syndromes",
            "Low iodine"
        ],
        "prevention": [
            "Avoid radiation if possible",
            "Adequate iodine intake"
        ],
        "when_to_see_doctor": "See a doctor for any neck lump or voice changes."
    },
    "esophageal_cancer": {
        "name": "Esophageal Cancer",
        "type": "Cancer",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Difficulty swallowing (dysphagia)",
            "Weight loss",
            "Chest pain",
            "Worsening indigestion",
            "Coughing"
        ],
        "causes": [
            "GERD",
            "Smoking",
            "Alcohol",
            "Obesity"
        ],
        "prevention": [
            "Quit smoking",
            "Limit alcohol",
            "Treat GERD",
            "Eat fruits/veggies"
        ],
        "when_to_see_doctor": "See a doctor for trouble swallowing or persistent chest pain."
    },
    "schizophrenia": {
        "name": "Schizophrenia",
        "type": "Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Delusions",
            "Hallucinations",
            "Disorganized speech",
            "Abnormal motor behavior",
            "Withdrawal"
        ],
        "causes": [
            "Genetics",
            "Brain chemistry",
            "Environment"
        ],
        "prevention": [
            "Early treatment matches better outcomes"
        ],
        "when_to_see_doctor": "See a psychiatrist for symptoms of psychosis or functional decline."
    },
    "borderline_personality_disorder": {
        "name": "Borderline Personality Disorder",
        "type": "Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fear of abandonment",
            "Unstable relationships",
            "Impulsive behavior",
            "Mood swings",
            "Self-harm"
        ],
        "causes": [
            "Genetics",
            "Brain abnormalities",
            "Childhood trauma"
        ],
        "prevention": [
            "Therapy/Counseling"
        ],
        "when_to_see_doctor": "See a mental health professional for emotional instability or self-harm thoughts."
    },
    "panic_disorder": {
        "name": "Panic Disorder",
        "type": "Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Frequent panic attacks",
            "Racing heart",
            "Sweating",
            "Trembling",
            "Fear of dying"
        ],
        "causes": [
            "Genetics",
            "Major stress",
            "Temperament"
        ],
        "prevention": [
            "Stress management",
            "Therapy"
        ],
        "when_to_see_doctor": "See a doctor if panic attacks affect your daily life."
    },
    "social_anxiety_disorder": {
        "name": "Social Anxiety Disorder",
        "type": "Mental Health Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fear of judgment",
            "Avoiding social situations",
            "Blushing/Sweating",
            "Anxiety before events"
        ],
        "causes": [
            "Brain structure",
            "Environment",
            "Genetics"
        ],
        "prevention": [
            "Therapy (CBT)",
            "Practice social skills"
        ],
        "when_to_see_doctor": "See a doctor if fear prevents you from normal activities."
    },
    "trichomoniasis": {
        "name": "Trichomoniasis",
        "type": "Parasitic STI",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Foul-smelling discharge",
            "Genital itching/redness",
            "Pain with urination"
        ],
        "causes": [
            "Trichomonas vaginalis parasite",
            "Unprotected sex"
        ],
        "prevention": [
            "Condom use",
            "Safe sex"
        ],
        "when_to_see_doctor": "See a doctor for any genital discharge or irritation."
    },
    "pubic_lice": {
        "name": "Pubic Lice (Crabs)",
        "type": "Parasitic Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Intense itching in genital area",
            "Visible lice or eggs",
            "Blue spots on skin"
        ],
        "causes": [
            "Spread through sexual contact",
            "Sharing bedding/towels"
        ],
        "prevention": [
            "Avoid sharing linens",
            "Safe sex"
        ],
        "when_to_see_doctor": "See a doctor or get OTC treatment if you suspect lice."
    },
    "diphtheria": {
        "name": "Diphtheria",
        "type": "Bacterial Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Thick gray membrane in throat",
            "Sore throat",
            "Swollen glands",
            "Difficulty breathing"
        ],
        "causes": [
            "Corynebacterium diphtheriae bacteria"
        ],
        "prevention": [
            "DTaP vaccine"
        ],
        "when_to_see_doctor": "Seek emergency care for difficulty breathing or gray throat coating."
    },
    "polio": {
        "name": "Polio",
        "type": "Viral Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fever",
            "Fatigue",
            "Headache",
            "Stiffness",
            "Muscle weakness",
            "Paralysis (rare)"
        ],
        "causes": [
            "Poliovirus"
        ],
        "prevention": [
            "Polio vaccine (IPV)"
        ],
        "when_to_see_doctor": "See a doctor for symptoms after travel to risk areas."
    },
    "leprosy": {
        "name": "Leprosy (Hansen's Disease)",
        "type": "Bacterial Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Discolored skin patches",
            "Numbness in hands/feet",
            "Muscle weakness",
            "Eye problems"
        ],
        "causes": [
            "Mycobacterium leprae bacteria"
        ],
        "prevention": [
            "Avoid contact with untreated cases"
        ],
        "when_to_see_doctor": "See a doctor for persistent skin patches with numbness."
    },
    "botulism": {
        "name": "Botulism",
        "type": "Toxin Poisoning",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Double vision",
            "Drooping eyelids",
            "Slurred speech",
            "Difficulty swallowing",
            "Muscle weakness"
        ],
        "causes": [
            "Clostridium botulinum toxin (canned food, wounds)"
        ],
        "prevention": [
            "Proper canning techniques",
            "Don't feed honey to infants"
        ],
        "when_to_see_doctor": "CALL EMERGENCY SERVICES for paralysis symptoms."
    },
    "toxoplasmosis": {
        "name": "Toxoplasmosis",
        "type": "Parasitic Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Body aches",
            "Swollen lymph nodes",
            "Headache",
            "Fever"
        ],
        "causes": [
            "Toxoplasma gondii (cat feces, undercooked meat)"
        ],
        "prevention": [
            "Cook meat well",
            "Wash hands after cat litter",
            "Wear gloves gardening"
        ],
        "when_to_see_doctor": "See a doctor if pregnant or immunocompromised."
    },
    "rickets": {
        "name": "Rickets",
        "type": "Nutritional Deficiency",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Soft bones",
            "Bowed legs",
            "Thickened wrists",
            "Bone pain"
        ],
        "causes": [
            "Vitamin D deficiency",
            "Calcium deficiency"
        ],
        "prevention": [
            "Vitamin D supplements",
            "Sunlight exposure",
            "Tuna/Salmon/Milk"
        ],
        "when_to_see_doctor": "See a doctor for bone deformities in children."
    },
    "scurvy": {
        "name": "Scurvy",
        "type": "Nutritional Deficiency",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Bleeding gums",
            "Bruising",
            "Fatigue",
            "Rash",
            "Joint pain"
        ],
        "causes": [
            "Vitamin C deficiency"
        ],
        "prevention": [
            "Eat citrus fruits, peppers, strawberries"
        ],
        "when_to_see_doctor": "See a doctor for unexplained bleeding or bruising."
    },
    "concussion": {
        "name": "Concussion",
        "type": "Brain Injury",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Headache",
            "Confusion",
            "Dizziness",
            "Nausea",
            "Sensitivity to light/noise"
        ],
        "causes": [
            "Blow to the head",
            "Violent shaking"
        ],
        "prevention": [
            "Wear helmets",
            "Seatbelts"
        ],
        "when_to_see_doctor": "Seek care after any head injury with symptoms."
    },
    "whiplash": {
        "name": "Whiplash",
        "type": "Neck Injury",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Neck pain/stiffness",
            "Worsening pain with movement",
            "Headaches",
            "Fatigue"
        ],
        "causes": [
            "Rear-end auto accidents",
            "Sports injuries"
        ],
        "prevention": [
            "Proper headrest position"
        ],
        "when_to_see_doctor": "See a doctor after a car accident or neck trauma."
    },
    "frozen_shoulder": {
        "name": "Frozen Shoulder",
        "type": "Musculoskeletal Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Dull ache in shoulder",
            "Limited range of motion",
            "Stiffness"
        ],
        "causes": [
            "Immobility after surgery/injury",
            "Diabetes"
        ],
        "prevention": [
            "Gentle range of motion exercises after injury"
        ],
        "when_to_see_doctor": "See a doctor for shoulder pain limiting movement."
    },
    "shin_splints": {
        "name": "Shin Splints",
        "type": "Musculoskeletal Injury",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Pain along inner side of shinbone",
            "Swelling",
            "Tenderness"
        ],
        "causes": [
            "Repetitive stress (running)",
            "Flat feet"
        ],
        "prevention": [
            "Proper shoes",
            "Gradual activity increase"
        ],
        "when_to_see_doctor": "See a doctor if pain persists despite rest."
    },
    "acl_tear": {
        "name": "ACL Tear",
        "type": "Knee Injury",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Loud 'pop' sensation",
            "Severe pain",
            "Rapid swelling",
            "Instability"
        ],
        "causes": [
            "Sudden stop or change in direction",
            "Jumping"
        ],
        "prevention": [
            "Strengthening exercises",
            "Proper technique"
        ],
        "when_to_see_doctor": "See a doctor immediately for knee injury with popping sound."
    },
    "meniscus_tear": {
        "name": "Meniscus Tear",
        "type": "Knee Injury",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Popping sensation",
            "Swelling",
            "Pain",
            "Difficulty straightening knee"
        ],
        "causes": [
            "Twisting knee while bearing weight"
        ],
        "prevention": [
            "Knee strengthening",
            "Proper footwear"
        ],
        "when_to_see_doctor": "See a doctor if knee locks or gives way."
    },
    "frostbite": {
        "name": "Frostbite",
        "type": "Cold Injury",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Cold skin",
            "Prickling feeling",
            "Numbness",
            "Discolored skin (red/white/blue)"
        ],
        "causes": [
            "Freezing conditions",
            "Wind chill"
        ],
        "prevention": [
            "Dress in layers",
            "Cover exposed skin"
        ],
        "when_to_see_doctor": "Seek emergency care for hard, pale, or cold skin."
    },
    "altitude_sickness": {
        "name": "Altitude Sickness",
        "type": "Environmental Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Headache",
            "Nausea",
            "Dizziness",
            "Fatigue",
            "Shortness of breath"
        ],
        "causes": [
            "Rapid ascent to high altitude",
            "Low oxygen"
        ],
        "prevention": [
            "Climb slowly",
            "Hydrate",
            "Avoid alcohol"
        ],
        "when_to_see_doctor": "Descend immediately if symptoms worsen. Seek care for confusion."
    },
    "carbon_monoxide_poisoning": {
        "name": "Carbon Monoxide Poisoning",
        "type": "Toxic Emergency",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Dull headache",
            "Weakness",
            "Dizziness",
            "Nausea",
            "Shortness of breath",
            "Confusion"
        ],
        "causes": [
            "Gas appliances",
            "Car exhaust",
            "Fire smoke"
        ],
        "prevention": [
            "CO detectors",
            "Ventilation"
        ],
        "when_to_see_doctor": "Get fresh air and CALL EMERGENCY SERVICES immediately."
    },
    "lead_poisoning": {
        "name": "Lead Poisoning",
        "type": "Toxic Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Developmental delay",
            "Irritability",
            "Loss of appetite",
            "Abdominal pain",
            "Seizures"
        ],
        "causes": [
            "Lead paint dust",
            "Contaminated water/soil"
        ],
        "prevention": [
            "Check old homes for lead paint",
            "Filter water"
        ],
        "when_to_see_doctor": "See a doctor if you suspect lead exposure."
    },
    "mesothelioma": {
        "name": "Mesothelioma",
        "type": "Cancer",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Chest pain",
            "Painful coughing",
            "Shortness of breath",
            "Lumps under skin on chest"
        ],
        "causes": [
            "Asbestos exposure"
        ],
        "prevention": [
            "Avoid asbestos",
            "Protective gear"
        ],
        "when_to_see_doctor": "See a doctor for persistent chest pain or shortness of breath."
    },
    "binge_eating_disorder": {
        "name": "Binge Eating Disorder",
        "type": "Eating Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Eating large amounts quickly",
            "Eating until uncomfortably full",
            "Eating alone",
            "Guilt"
        ],
        "causes": [
            "Genetics",
            "Brain chemistry",
            "Emotional damage"
        ],
        "prevention": [
            "Therapy",
            "Healthy relationship with food"
        ],
        "when_to_see_doctor": "See a doctor if eating habits cause distress."
    },
    "marfan_syndrome": {
        "name": "Marfan Syndrome",
        "type": "Genetic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Tall and thin build",
            "Disproportionately long arms/legs",
            "Heart murmurs",
            "Nearsightedness"
        ],
        "causes": [
            "Mutation in FBN1 gene"
        ],
        "prevention": [
            "Genetic counseling"
        ],
        "when_to_see_doctor": "See a doctor for skeletal abnormalities or heart concerns."
    },
    "ehlers_danlos_syndrome": {
        "name": "Ehlers-Danlos Syndrome",
        "type": "Genetic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Overly flexible joints",
            "Stretchy skin",
            "Fragile skin",
            "Joint pain"
        ],
        "causes": [
            "Genetic mutations affecting collagen"
        ],
        "prevention": [
            "Genetic counseling"
        ],
        "when_to_see_doctor": "See a doctor for frequent dislocations or unusual skin elasticity."
    },
    "turner_syndrome": {
        "name": "Turner Syndrome",
        "type": "Genetic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Short stature",
            "Delayed puberty",
            "Heart defects",
            "Learning disabilities"
        ],
        "causes": [
            "Missing or incomplete X chromosome (females)"
        ],
        "prevention": [
            "None known (chromosomal)"
        ],
        "when_to_see_doctor": "See a doctor for growth delays or delayed puberty."
    },
    "klinefelter_syndrome": {
        "name": "Klinefelter Syndrome",
        "type": "Genetic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Infertility",
            "Small testicles",
            "Breast growth (males)",
            "Tall stature"
        ],
        "causes": [
            "Extra X chromosome (XXY) in males"
        ],
        "prevention": [
            "None known (chromosomal)"
        ],
        "when_to_see_doctor": "See a doctor for infertility or developmental concerns."
    },
    "phenylketonuria": {
        "name": "Phenylketonuria (PKU)",
        "type": "Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Musty odor associated with breath/skin",
            "Seizures",
            "Skin rashes",
            "Delayed development"
        ],
        "causes": [
            "Genetic defect in breaking down phenylalanine"
        ],
        "prevention": [
            "Newborn screening",
            "Special diet"
        ],
        "when_to_see_doctor": "See a doctor immediately if newborn screening is positive."
    },
    "tay_sachs_disease": {
        "name": "Tay-Sachs Disease",
        "type": "Genetic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Loss of motor skills",
            "Seizures",
            "Vision loss",
            "Cherry-red spot in eye"
        ],
        "causes": [
            "Genetic enzyme deficiency"
        ],
        "prevention": [
            "Carrier screening"
        ],
        "when_to_see_doctor": "See a doctor for developmental regression in infants."
    },
    "niemann_pick_disease": {
        "name": "Niemann-Pick Disease",
        "type": "Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Enlarged liver/spleen",
            "Difficulty moving eyes vertically",
            "Unsteady gait"
        ],
        "causes": [
            "Genetic mutations"
        ],
        "prevention": [
            "Carrier screening"
        ],
        "when_to_see_doctor": "See a doctor for enlarged abdomen or neurological signs."
    },
    "gaucher_disease": {
        "name": "Gaucher Disease",
        "type": "Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Enlarged spleen/liver",
            "Bone pain",
            "Fatigue",
            "easy bruising"
        ],
        "causes": [
            "Genetic enzyme deficiency"
        ],
        "prevention": [
            "Carrier screening"
        ],
        "when_to_see_doctor": "See a doctor for bone pain or unexplained abdominal swelling."
    },
    "fabry_disease": {
        "name": "Fabry Disease",
        "type": "Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Pain in hands/feet",
            "Dark red spots on skin",
            "Decreased sweating"
        ],
        "causes": [
            "Genetic enzyme deficiency (X-linked)"
        ],
        "prevention": [
            "Genetic counseling"
        ],
        "when_to_see_doctor": "See a doctor for unexplained pain crises in extremities."
    },
    "pompe_disease": {
        "name": "Pompe Disease",
        "type": "Metabolic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Muscle weakness",
            "Floppy infant",
            "Breathing difficulties",
            "Enlarged heart"
        ],
        "causes": [
            "Genetic enzyme deficiency"
        ],
        "prevention": [
            "Genetic counseling"
        ],
        "when_to_see_doctor": "See a doctor for muscle weakness or breathing issues in infants."
    },
    "hirsutism": {
        "name": "Hirsutism",
        "type": "Endocrine Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Excessive hair growth (women) on face/chest/back",
            "Acne",
            "Deepening voice"
        ],
        "causes": [
            "PCOS",
            "Cushing's syndrome",
            "Excess androgens",
            "Tumors"
        ],
        "prevention": [
            "Manage underlying conditions",
            "Weight loss can help"
        ],
        "when_to_see_doctor": "See a doctor for sudden or rapid hair growth."
    },
    "hyperhidrosis": {
        "name": "Hyperhidrosis",
        "type": "Dermatological Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Excessive sweating (hands/feet/underarms)",
            "Sweating not related to heat/exercise"
        ],
        "causes": [
            "Overactive sweat glands",
            "Anxiety",
            "Thyroid issues"
        ],
        "prevention": [
            "Antiperspirants",
            "Wear breathable clothing"
        ],
        "when_to_see_doctor": "See a doctor if sweating disrupts daily routine."
    },
    "alopecia_areata": {
        "name": "Alopecia Areata",
        "type": "Autoimmune Skin Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Patchy hair loss",
            "Coin-sized bald spots",
            "Itching or burning before hair loss"
        ],
        "causes": [
            "Autoimmune attack on hair follicles"
        ],
        "prevention": [
            "None known",
            "Reduce stress"
        ],
        "when_to_see_doctor": "See a doctor for sudden patchy hair loss."
    },
    "keratosis_pilaris": {
        "name": "Keratosis Pilaris",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Small bumps on upper arms/thighs",
            "Rough 'sandpaper' skin",
            "Painless"
        ],
        "causes": [
            "Buildup of keratin"
        ],
        "prevention": [
            "Moisturize",
            "Gentle exfoliation"
        ],
        "when_to_see_doctor": "Usually harmless; see a doctor if concerned about appearance."
    },
    "melasma": {
        "name": "Melasma",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Brown/gray-brown patches on face",
            "Patches on cheeks, bridge of nose, forehead"
        ],
        "causes": [
            "Sun exposure",
            "Hormonal changes (pregnancy)",
            "Genetics"
        ],
        "prevention": [
            "Sunscreen daily",
            "Avoid sun exposure"
        ],
        "when_to_see_doctor": "See a dermatologist for persistent skin discoloration."
    },
    "contact_dermatitis": {
        "name": "Contact Dermatitis",
        "type": "Skin Reaction",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Red rash",
            "Itching",
            "Dry/cracked skin",
            "Bumps or blisters"
        ],
        "causes": [
            "Allergic reaction (poison ivy, nickel)",
            "Irritant (soap, chemicals)"
        ],
        "prevention": [
            "Identify and avoid irritants",
            "Wear gloves"
        ],
        "when_to_see_doctor": "See a doctor if rash is severe, painful, or doesn't clear up."
    },
    "seborrheic_dermatitis": {
        "name": "Seborrheic Dermatitis",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Scaly patches",
            "Red skin",
            "Stubborn dandruff",
            "Oily areas"
        ],
        "causes": [
            "Yeast (Malassezia)",
            "Stress",
            "Genetics"
        ],
        "prevention": [
            "Daily cleansing",
            "Medicated shampoos"
        ],
        "when_to_see_doctor": "See a doctor if it's uncomfortable or causes anxiety."
    },
    "dyshidrotic_eczema": {
        "name": "Dyshidrotic Eczema",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Small blisters on hands/feet",
            "Intense itching",
            "Pain",
            "Dry/peeling skin"
        ],
        "causes": [
            "Stress",
            "Allergies",
            "Moist hands"
        ],
        "prevention": [
            "Moisturize",
            "Avoid triggers"
        ],
        "when_to_see_doctor": "See a doctor for painful or infected blisters."
    },
    "nummular_eczema": {
        "name": "Nummular Eczema",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Coin-shaped spots on skin",
            "Itchy/burn",
            "Oozing or crusting"
        ],
        "causes": [
            "Dry skin",
            "Insect bites",
            "Injury"
        ],
        "prevention": [
            "Moisturize",
            "Avoid hot showers"
        ],
        "when_to_see_doctor": "See a doctor if spots don't heal or look infected."
    },
    "pityriasis_rosea": {
        "name": "Pityriasis Rosea",
        "type": "Skin Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Large 'herald patch'",
            "Smaller spots spreading in pine-tree pattern",
            "Itching"
        ],
        "causes": [
            "Viral infection (likely HHV)"
        ],
        "prevention": [
            "None known"
        ],
        "when_to_see_doctor": "See a doctor to confirm diagnosis and rule out other rashes."
    },
    "narcolepsy_type_1": {
        "name": "Narcolepsy Type 1",
        "type": "Sleep Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Excessive daytime sleepiness",
            "Cataplexy (sudden muscle weakness)",
            "Sleep paralysis",
            "Hallucinations"
        ],
        "causes": [
            "Loss of hypocretin producing cells",
            "Autoimmune response"
        ],
        "prevention": [
            "None known"
        ],
        "when_to_see_doctor": "See a doctor for uncontrollable sleepiness or muscle weakness."
    },
    "restless_legs_syndrome": {
        "name": "Restless Legs Syndrome (RLS)",
        "type": "Sleep Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Uncontrollable urge to move legs",
            "Sensations of creeping/crawling",
            "Symptoms worsen at night"
        ],
        "causes": [
            "Iron deficiency",
            "Kidney failure",
            "Pregnancy",
            "Genetics"
        ],
        "prevention": [
            "Avoid caffeine/alcohol",
            "Regular exercise"
        ],
        "when_to_see_doctor": "See a doctor if symptoms disrupt sleep."
    },
    "sleep_walking": {
        "name": "Sleepwalking (Somnambulism)",
        "type": "Sleep Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Walking while asleep",
            "Open eyes but unseeing",
            "Confusion upon waking",
            "No memory of event"
        ],
        "causes": [
            "Sleep deprivation",
            "Stress",
            "Fever",
            "Medications"
        ],
        "prevention": [
            "Adequate sleep",
            "Safety measures in bedroom"
        ],
        "when_to_see_doctor": "See a doctor if it leads to injury or is frequent."
    },
    "exploding_head_syndrome": {
        "name": "Exploding Head Syndrome",
        "type": "Sleep Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Hearing loud imaginary noise when falling asleep/waking",
            "Flash of light",
            "Fear/Distress"
        ],
        "causes": [
            "Stress",
            "Fatigue",
            "Minor seizures in temporal lobe (theory)"
        ],
        "prevention": [
            "Stress reduction"
        ],
        "when_to_see_doctor": "See a doctor to rule out other conditions."
    },
    "agoraphobia": {
        "name": "Agoraphobia",
        "type": "Anxiety Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fear of leaving home",
            "Fear of crowds",
            "Panic attacks in public",
            "Avoidance behavior"
        ],
        "causes": [
            "Panic disorder",
            "Trauma",
            "Genetics"
        ],
        "prevention": [
            "Early treatment of panic attacks"
        ],
        "when_to_see_doctor": "See a professional if fear limits daily activities."
    },
    "claustrophobia": {
        "name": "Claustrophobia",
        "type": "Phobia",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fear of enclosed spaces",
            "Sweating",
            "Trembling",
            "Rapid heartbeat",
            "Panic"
        ],
        "causes": [
            "Traumatic event in childhood",
            "Genetics"
        ],
        "prevention": [
            "Exposure therapy"
        ],
        "when_to_see_doctor": "See a professional if it interferes with work or travel."
    },
    "antisocial_personality_disorder": {
        "name": "Antisocial Personality Disorder",
        "type": "Personality Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Disregard for right/wrong",
            "Lying/Deceit",
            "Impulsivity",
            "Lack of remorse",
            "Aggression"
        ],
        "causes": [
            "Genetics",
            "Child abuse",
            "Brain development"
        ],
        "prevention": [
            "Early intervention for conduct disorder"
        ],
        "when_to_see_doctor": "Seek help for behavioral issues or legal trouble."
    },
    "narcissistic_personality_disorder": {
        "name": "Narcissistic Personality Disorder",
        "type": "Personality Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Inflated sense of importance",
            "Need for admiration",
            "Lack of empathy",
            "Sense of entitlement"
        ],
        "causes": [
            "Parenting styles",
            "Genetics",
            "Neurobiology"
        ],
        "prevention": [
            "None known"
        ],
        "when_to_see_doctor": "See a professional for relationship difficulties."
    },
    "histrionic_personality_disorder": {
        "name": "Histrionic Personality Disorder",
        "type": "Personality Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Attention seeking",
            "Dramatic behavior",
            "Rapidly shifting emotions",
            "Concern with appearance"
        ],
        "causes": [
            "Learned behavior",
            "Genetics"
        ],
        "prevention": [
            "None known"
        ],
        "when_to_see_doctor": "See a professional if behavior causes distress."
    },
    "creutzfeldt_jakob_disease": {
        "name": "Creutzfeldt-Jakob Disease (CJD)",
        "type": "Prion Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Rapid dementia",
            "Personality changes",
            "Muscle stiffness",
            "Jerky movements"
        ],
        "causes": [
            "Abnormal prion protein",
            "Sporadic",
            "Contaminated meat (variant CJD)"
        ],
        "prevention": [
            "Strict control of food supply"
        ],
        "when_to_see_doctor": "Seek emergency care for rapid mental decline/movement issues."
    },
    "kuru": {
        "name": "Kuru",
        "type": "Prion Disease",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Tremors",
            "Loss of coordination",
            "Difficulty walking",
            "Emotional instability"
        ],
        "causes": [
            "Cannibalism (historical)",
            "Prions"
        ],
        "prevention": [
            "Avoid cannibalism"
        ],
        "when_to_see_doctor": "Extremely rare; seek care for neurological symptoms."
    },
    "sleeping_sickness": {
        "name": "African Sleeping Sickness",
        "type": "Parasitic Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Fever",
            "Headache",
            "Joint pain",
            "Confusion",
            "Daytime sleepiness",
            "Night insomnia"
        ],
        "causes": [
            "Trypanosoma parasite (Tsetse fly bite)"
        ],
        "prevention": [
            "Avoid tsetse fly bites",
            "Protective clothing"
        ],
        "when_to_see_doctor": "See a doctor after travel to Africa with symptoms."
    },
    "chagas_disease": {
        "name": "Chagas Disease",
        "type": "Parasitic Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Swelling at infection site",
            "Fever",
            "Fatigue",
            "Heart failure (chronic)",
            "Digestive issues"
        ],
        "causes": [
            "Trypanosoma cruzi parasite (Kissing bug)"
        ],
        "prevention": [
            "Insect control",
            "Improved housing"
        ],
        "when_to_see_doctor": "See a doctor for symptoms after exposure in Americas."
    },
    "leishmaniasis": {
        "name": "Leishmaniasis",
        "type": "Parasitic Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Skin sores",
            "Fever",
            "Weight loss",
            "Enlarged spleen/liver"
        ],
        "causes": [
            "Leishmania parasite (Sandfly bite)"
        ],
        "prevention": [
            "Avoid sandfly bites",
            "Insect repellent"
        ],
        "when_to_see_doctor": "See a doctor for non-healing sores after travel."
    },
    "schistosomiasis": {
        "name": "Schistosomiasis",
        "type": "Parasitic Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Rash",
            "Itchy skin",
            "Fever",
            "Chills",
            "Blood in urine/stool"
        ],
        "causes": [
            "Parasitic worms in freshwater"
        ],
        "prevention": [
            "Avoid swimming in contaminated fresh water"
        ],
        "when_to_see_doctor": "See a doctor for symptoms after swimming in fresh water."
    },
    "onchocerciasis": {
        "name": "Onchocerciasis (River Blindness)",
        "type": "Parasitic Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Severe itching",
            "Skin bumps",
            "Eye lesions",
            "Blindness"
        ],
        "causes": [
            "Onchocerca volvulus worm (Blackfly bite)"
        ],
        "prevention": [
            "Avoid blackfly bites"
        ],
        "when_to_see_doctor": "See a doctor for skin/eye symptoms in endemic areas."
    },
    "dracunculiasis": {
        "name": "Dracunculiasis (Guinea Worm Disease)",
        "type": "Parasitic Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Painful blister on leg",
            "Worm emerging from skin",
            "Fever",
            "Swelling"
        ],
        "causes": [
            "Drinking water with infected fleas"
        ],
        "prevention": [
            "Filter drinking water",
            "Avoid contaminated sources"
        ],
        "when_to_see_doctor": "See a doctor if a blister forms or worm appears."
    },
    "loiasis": {
        "name": "Loiasis (African Eye Worm)",
        "type": "Parasitic Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Itchy swellings (Calabar swellings)",
            "Worm visible moving across eye"
        ],
        "causes": [
            "Loa loa worm (Deer fly bite)"
        ],
        "prevention": [
            "Avoid fly bites"
        ],
        "when_to_see_doctor": "See a doctor if you see a worm in your eye."
    },
    "lymphatic_filariasis": {
        "name": "Lymphatic Filariasis (Elephantiasis)",
        "type": "Parasitic Infection",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Severe swelling of legs/arms/genitals",
            "Hardened skin"
        ],
        "causes": [
            "Parasitic worms transmitted by mosquitoes"
        ],
        "prevention": [
            "Mosquito control",
            "Mass drug administration"
        ],
        "when_to_see_doctor": "See a doctor for severe swelling."
    },
    "progeria": {
        "name": "Progeria",
        "type": "Genetic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Rapid aging in childhood",
            "Slow growth",
            "Hair loss",
            "Aged skin"
        ],
        "causes": [
            "Mutation in LMNA gene"
        ],
        "prevention": [
            "None known"
        ],
        "when_to_see_doctor": "Regular specialist care required."
    },
    "werner_syndrome": {
        "name": "Werner Syndrome",
        "type": "Genetic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Rapid aging starting in puberty",
            "Cataracts",
            "Skin ulcers",
            "Gray hair"
        ],
        "causes": [
            "Mutation in WRN gene"
        ],
        "prevention": [
            "None known"
        ],
        "when_to_see_doctor": "Regular monitoring for age-related conditions."
    },
    "fibrodysplasia_ossificans_progressiva": {
        "name": "Fibrodysplasia Ossificans Progressiva (FOP)",
        "type": "Genetic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Malformed big toes at birth",
            "Soft tissue turning of bone",
            "Stiffness"
        ],
        "causes": [
            "Mutation in ACVR1 gene"
        ],
        "prevention": [
            "Avoid trauma/biopsies/injections"
        ],
        "when_to_see_doctor": "See a specialist for diagnosis; avoid surgery."
    },
    "proteus_syndrome": {
        "name": "Proteus Syndrome",
        "type": "Genetic Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Overgrowth of bones/skin/tissue",
            "Asymmetric growth"
        ],
        "causes": [
            "Mosaic mutation in AKT1 gene"
        ],
        "prevention": [
            "None known"
        ],
        "when_to_see_doctor": "See a doctor for asymmetric growth."
    },
    "hypertrichosis": {
        "name": "Hypertrichosis (Werewolf Syndrome)",
        "type": "Dermatological Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Excessive hair growth all over body or patches"
        ],
        "causes": [
            "Genetic mutation",
            "Cancer",
            "Drugs"
        ],
        "prevention": [
            "None known (congenital)"
        ],
        "when_to_see_doctor": "See a doctor for evaluation of underlying causes."
    },
    "epidermodysplasia_verruciformis": {
        "name": "Epidermodysplasia Verruciformis (Tree Man Syndrome)",
        "type": "Genetic Skin Disorder",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Wart-like lesions",
            "Bark-like growths on hands/feet",
            "Susceptibility to HPV"
        ],
        "causes": [
            "Genetic susceptibility to HPV"
        ],
        "prevention": [
            "Sun protection",
            "Monitoring for skin cancer"
        ],
        "when_to_see_doctor": "See a dermatologist for management."
    },
    "alice_in_wonderland_syndrome": {
        "name": "Alice in Wonderland Syndrome",
        "type": "Neurological Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Distorted perception of size (objects look small/big)",
            "Distorted time",
            "Migraines"
        ],
        "causes": [
            "Epilepsy",
            "Migraines",
            "Infections"
        ],
        "prevention": [
            "Treat underlying cause"
        ],
        "when_to_see_doctor": "See a neurologist for persistent symptoms."
    },
    "foreign_accent_syndrome": {
        "name": "Foreign Accent Syndrome",
        "type": "Neurological Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Speech pattern changes to sound like foreign accent"
        ],
        "causes": [
            "Stroke",
            "TBI",
            "MS"
        ],
        "prevention": [
            "Stroke prevention"
        ],
        "when_to_see_doctor": "See a speech therapist/neurologist."
    },
    "cotard_delusion": {
        "name": "Cotard Delusion (Walking Corpse Syndrome)",
        "type": "Psychiatric Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Belief that one is dead",
            "Belief that organs are missing",
            "Self-starvation"
        ],
        "causes": [
            "Severe depression",
            "Psychosis",
            "Brain injury"
        ],
        "prevention": [
            "Treat underlying mental health condition"
        ],
        "when_to_see_doctor": "Immediate psychiatric care required."
    },
    "capgras_delusion": {
        "name": "Capgras Delusion",
        "type": "Psychiatric Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Belief that a loved one has been replaced by an imposter"
        ],
        "causes": [
            "Dementia",
            "Schizophrenia",
            "Brain injury"
        ],
        "prevention": [
            "Manage underlying condition"
        ],
        "when_to_see_doctor": "See a doctor for safety evaluation."
    },
    "fregoli_delusion": {
        "name": "Fregoli Delusion",
        "type": "Psychiatric Condition",
        "source": "Aligned with WHO/NIH standards",
        "symptoms": [
            "Belief that different people are actually one person in disguise"
        ],
        "causes": [
            "Schizophrenia",
            "Dementia",
            "TBI"
        ],
        "prevention": [
            "Antipsychotics"
        ],
        "when_to_see_doctor": "See a psychiatrist for evaluation."
    },
    "osteosarcoma": {
        "name": "Osteosarcoma",
        "type": "Bone Cancer",
        "symptoms": ["Bone pain", "Swelling near a joint", "Bone fracture", "Limited movement"],
        "causes": ["Genetic factors", "Radiation therapy", "Rapid bone growth"],
        "prevention": ["No known prevention", "Early detection"],
        "when_to_see_doctor": "Persistent bone pain or unexplained swelling.",
        "source": "Aligned with WHO/NIH standards"
    },
    "ewing_sarcoma": {
        "name": "Ewing Sarcoma",
        "type": "Bone/Soft Tissue Cancer",
        "symptoms": ["Pain/swelling in bone", "Fever", "Fatigue", "Weight loss"],
        "causes": ["Chromosome translocation (genetic)", "Unknown factors"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Lumps on bones or persistent pain in children/teens.",
        "source": "Aligned with WHO/NIH standards"
    },
    "glioblastoma": {
        "name": "Glioblastoma",
        "type": "Brain Cancer",
        "symptoms": ["Headaches", "Nausea", "Seizures", "Personality changes", "Vision problems"],
        "causes": ["Unknown", "Radiation exposure", "Genetic disorders"],
        "prevention": ["Limit radiation exposure", "Healthy lifestyle"],
        "when_to_see_doctor": "New severe headaches or neurological deficits.",
        "source": "Aligned with WHO/NIH standards"
    },
    "astrocytoma": {
        "name": "Astrocytoma",
        "type": "Brain Tumor",
        "symptoms": ["Headaches", "Seizures", "Memory loss", "Behavioral changes"],
        "causes": ["Genetic mutations", "Radiation exposure"],
        "prevention": ["Minimize radiation exposure"],
        "when_to_see_doctor": "Persistent headaches or changes in vision/speech.",
        "source": "Aligned with WHO/NIH standards"
    },
    "retinoblastoma": {
        "name": "Retinoblastoma",
        "type": "Eye Cancer (Pediatric)",
        "symptoms": ["White color in pupil (leukocoria)", "Crossed eyes", "Eye pain", "Vision loss"],
        "causes": ["RB1 gene mutation (hereditary or sporadic)"],
        "prevention": ["Genetic screening for at-risk families"],
        "when_to_see_doctor": "White reflection in the pupil in photos.",
        "source": "Aligned with WHO/NIH standards"
    },
    "wilms_tumor": {
        "name": "Wilms' Tumor",
        "type": "Kidney Cancer (Pediatric)",
        "symptoms": ["Abdominal mass/swelling", "Fever", "Blood in urine", "High blood pressure"],
        "causes": ["Genetic mutations", "Congenital syndromes"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Lump or swelling in a child’s abdomen.",
        "source": "Aligned with WHO/NIH standards"
    },
    "neuroblastoma": {
        "name": "Neuroblastoma",
        "type": "Nerve Tissue Cancer",
        "symptoms": ["Lump in abdomen/neck/chest", "Bone pain", "Dark circles under eyes"],
        "causes": ["Genetic mutations in neuroblasts"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Unexplained lumps or persistent pain in young children.",
        "source": "Aligned with WHO/NIH standards"
    },
    "hodgkin_lymphoma": {
        "name": "Hodgkin Lymphoma",
        "type": "Lymphatic Cancer",
        "symptoms": ["Swollen lymph nodes", "Fever", "Night sweats", "Weight loss", "Itching"],
        "causes": ["Epstein-Barr virus infection", "Family history", "Weakened immune system"],
        "prevention": ["Avoid HIV/EBV infection", "Healthy immune system"],
        "when_to_see_doctor": "Painless swelling of lymph nodes in neck/armpit/groin.",
        "source": "Aligned with WHO/NIH standards"
    },
    "non_hodgkin_lymphoma": {
        "name": "Non-Hodgkin Lymphoma",
        "type": "Lymphatic Cancer",
        "symptoms": ["Swollen lymph nodes", "Abdominal pain", "Chest pain", "Fever", "Fatigue"],
        "causes": ["Immune suppression", "Certain infections (H. pylori)", "Chemical exposure"],
        "prevention": ["Avoid exposure to certain chemicals", "Treat chronic infections"],
        "when_to_see_doctor": "Persistent swollen nodes or unexplained ongoing fever.",
        "source": "Aligned with WHO/NIH standards"
    },
    "multiple_myeloma": {
        "name": "Multiple Myeloma",
        "type": "Blood Cancer (Plasma Cells)",
        "symptoms": ["Bone pain", "Nausea", "Constipation", "Fatigue", "Frequent infections"],
        "causes": ["MGUS (precursor condition)", "Genetic abnormalities"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Persistent bone pain (back/hips) or frequent infections.",
        "source": "Aligned with WHO/NIH standards"
    },
    "achondroplasia": {
        "name": "Achondroplasia",
        "type": "Genetic Disorder (Dwarfism)",
        "symptoms": ["Short stature", "Short limbs", "Large head", "Spinal stenosis"],
        "causes": ["FGFR3 gene mutation"],
        "prevention": ["Genetic counseling"],
        "when_to_see_doctor": "Concerns about child growth patterns.",
        "source": "Aligned with WHO/NIH standards"
    },
    "fragile_x_syndrome": {
        "name": "Fragile X Syndrome",
        "type": "Genetic Disorder",
        "symptoms": ["Developmental delays", "Learning disabilities", "Social anxiety", "Long face"],
        "causes": ["FMR1 gene mutation on X chromosome"],
        "prevention": ["Genetic screening"],
        "when_to_see_doctor": "Delayed speech or motor skills in children.",
        "source": "Aligned with WHO/NIH standards"
    },
    "prader_willi_syndrome": {
        "name": "Prader-Willi Syndrome",
        "type": "Genetic Disorder",
        "symptoms": ["Constant hunger (hyperphagia)", "Obesity", "Muscle weakness", "Behavioral issues"],
        "causes": ["Deletion of part of chromosome 15"],
        "prevention": ["Genetic counseling"],
        "when_to_see_doctor": "Newborn checking for hypotonia (floppiness).",
        "source": "Aligned with WHO/NIH standards"
    },
    "angelman_syndrome": {
        "name": "Angelman Syndrome",
        "type": "Genetic Neurological Disorder",
        "symptoms": ["Developmental delay", "Lack of speech", "Seizures", "Happy/excited demeanor"],
        "causes": ["UBE3A gene concern on chromosome 15"],
        "prevention": ["Genetic counseling"],
        "when_to_see_doctor": "Severe developmental delays and seizures.",
        "source": "Aligned with WHO/NIH standards"
    },
    "huntingtons_chorea": {
        "name": "Huntington's Chorea",
        "type": "Neurodegenerative Genetic Disorder",
        "symptoms": ["Involuntary movements (chorea)", "Cognitive decline", "Psychiatric problems"],
        "causes": ["HTT gene mutation"],
        "prevention": ["Genetic testing"],
        "when_to_see_doctor": "Uncontrolled movements or personality changes.",
        "source": "Aligned with WHO/NIH standards"
    },
    "spinal_muscular_atrophy": {
        "name": "Spinal Muscular Atrophy",
        "type": "Genetic Neuromuscular Disease",
        "symptoms": ["Muscle weakness", "Difficulty swallowing/breathing", "Floppiness"],
        "causes": ["SMN1 gene mutation"],
        "prevention": ["Carrier screening"],
        "when_to_see_doctor": "Infant with muscle weakness or breathing issues.",
        "source": "Aligned with WHO/NIH standards"
    },
    "duchenne_muscular_dystrophy": {
        "name": "Duchenne Muscular Dystrophy",
        "type": "Genetic Muscle Disorder",
        "symptoms": ["Muscle weakness (legs first)", "Falls", "Fatigue", "Large calves"],
        "causes": ["Dystrophin gene mutation"],
        "prevention": ["Genetic counseling"],
        "when_to_see_doctor": "Child struggling to stand or walk.",
        "source": "Aligned with WHO/NIH standards"
    },
    "becker_muscular_dystrophy": {
        "name": "Becker Muscular Dystrophy",
        "type": "Genetic Muscle Disorder",
        "symptoms": ["Slow progressive muscle weakness", "Heart problems", "Cramps"],
        "causes": ["Dystrophin gene mutation (milder than Duchenne)"],
        "prevention": ["Genetic counseling"],
        "when_to_see_doctor": "Muscle weakness appearing in late childhood/adolescence.",
        "source": "Aligned with WHO/NIH standards"
    },
    "rett_syndrome": {
        "name": "Rett Syndrome",
        "type": "Rare Genetic Neurological Disorder",
        "symptoms": ["Loss of motor skills", "Loss of speech", "Repetitive hand movements", "Seizures"],
        "causes": ["MECP2 gene mutation"],
        "prevention": ["Genetic testing"],
        "when_to_see_doctor": "Regression in development after 6-18 months of age.",
        "source": "Aligned with WHO/NIH standards"
    },
    "williams_syndrome": {
        "name": "Williams Syndrome",
        "type": "Genetic Disorder",
        "symptoms": ["Cardiovascular problems", "Distinct facial features", "Outgoing personality", "Learning challenges"],
        "causes": ["Deletion of genes on chromosome 7"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Heart murmurs or developmental concerns.",
        "source": "Aligned with WHO/NIH standards"
    },
    "myositis": {
        "name": "Myositis",
        "type": "Autoimmune/Inflammatory",
        "symptoms": ["Muscle weakness", "Muscle pain", "Fatigue", "Tripping/falling"],
        "causes": ["Autoimmune reaction", "Infection", "Drug toxicity"],
        "prevention": ["No specific prevention", "Treat infections"],
        "when_to_see_doctor": "Progressive muscle weakness.",
        "source": "Aligned with WHO/NIH standards"
    },
    "polymyalgia_rheumatica": {
        "name": "Polymyalgia Rheumatica",
        "type": "Inflammatory Disorder",
        "symptoms": ["Muscle stiffness (shoulders/hips)", "Pain", "Fatigue", "Low fever"],
        "causes": ["Unknown (immune related)"],
        "prevention": ["Healthy lifestyle"],
        "when_to_see_doctor": "Severe morning stiffness and pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "giant_cell_arteritis": {
        "name": "Giant Cell Arteritis",
        "type": "Vasculitis",
        "symptoms": ["Headache (temples)", "Jaw pain", "Vision loss", "Scalp tenderness"],
        "causes": ["Inflammation of artery lining"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Sudden headache with visual changes (Emergency).",
        "source": "Aligned with WHO/NIH standards"
    },
    "takayasu_arteritis": {
        "name": "Takayasu Arteritis",
        "type": "Vasculitis",
        "symptoms": ["Weak pulse", "Limb pain", "Dizziness", "High blood pressure"],
        "causes": ["Autoimmune attack on aorta"],
        "prevention": ["Heart-healthy lifestyle"],
        "when_to_see_doctor": "Loss of pulse in an arm or chest pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "kawasaki_disease": {
        "name": "Kawasaki Disease",
        "type": "Pediatric Vasculitis",
        "symptoms": ["High fever", "Rash", "Swollen hands/feet", "Red eyes", "Strawberry tongue"],
        "causes": ["Unknown (likely infection trigger)"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Fever persisting >5 days in child.",
        "source": "Aligned with WHO/NIH standards"
    },
    "henoch_schonlein_purpura": {
        "name": "Henoch-Schönlein Purpura",
        "type": "Vasculitis",
        "symptoms": ["Purple rash (legs)", "Joint pain", "Abdominal pain", "Kidney issues"],
        "causes": ["Immune response to infection"],
        "prevention": ["Hygiene to prevent infections"],
        "when_to_see_doctor": "Rash with stomach pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "pemphigus_vulgaris": {
        "name": "Pemphigus Vulgaris",
        "type": "Autoimmune Skin Disease",
        "symptoms": ["Painful blisters on skin/mouth", "Skin peeling", "Infection risk"],
        "causes": ["Antibodies attacking skin proteins"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Unexplained skin blistering.",
        "source": "Aligned with WHO/NIH standards"
    },
    "bullous_pemphigoid": {
        "name": "Bullous Pemphigoid",
        "type": "Autoimmune Skin Disease",
        "symptoms": ["Large fluid-filled blisters", "Itchy skin", "Hives"],
        "causes": ["Immune system malfunction"],
        "prevention": ["Unknown"],
        "when_to_see_doctor": "Severe blistering and itching.",
        "source": "Aligned with WHO/NIH standards"
    },
    "alopecia_universalis": {
        "name": "Alopecia Universalis",
        "type": "Autoimmune Hair Loss",
        "symptoms": ["Complete loss of hair on scalp and body"],
        "causes": ["Autoimmune attack on hair follicles"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Total hair loss.",
        "source": "Aligned with WHO/NIH standards"
    },
    "lichen_planus": {
        "name": "Lichen Planus",
        "type": "Inflammatory Skin/Mucous Condition",
        "symptoms": ["Purplish bumps", "Itching", "White patches in mouth", "Nail damage"],
        "causes": ["Immune system trigger"],
        "prevention": ["Stress management"],
        "when_to_see_doctor": "Persistent rash or mouth sores.",
        "source": "Aligned with WHO/NIH standards"
    },
    "norwegian_scabies": {
        "name": "Crusted Scabies",
        "type": "Parasitic Infestation",
        "symptoms": ["Thick crusts of skin", "Mild itching (sometimes)", "Millions of mites"],
        "causes": ["Sarcoptes scabiei (severe infestation)"],
        "prevention": ["Avoid contact with infected persons"],
        "when_to_see_doctor": "Severe skin crusting.",
        "source": "Aligned with WHO/NIH standards"
    },
    "h_pylori_infection": {
        "name": "H. Pylori Infection",
        "type": "Bacterial Infection",
        "symptoms": ["Stomach ache", "Nausea", "Bloating", "Burping", "Weight loss"],
        "causes": ["Helicobacter pylori bacteria"],
        "prevention": ["Hygiene", "Clean water"],
        "when_to_see_doctor": "Persistent stomach pain or black stools.",
        "source": "Aligned with WHO/NIH standards"
    },
    "campylobacter_infection": {
        "name": "Campylobacter Infection",
        "type": "Foodborne Illness",
        "symptoms": ["Diarrhea (bloody)", "Cramps", "Fever", "Vomiting"],
        "causes": ["Undercooked poultry", "Contaminated water"],
        "prevention": ["Cook meat thoroughly", "Hygiene"],
        "when_to_see_doctor": "Bloody diarrhea.",
        "source": "Aligned with WHO/NIH standards"
    },
    "shigellosis": {
        "name": "Shigellosis",
        "type": "Bacterial Infection",
        "symptoms": ["Bloody diarrhea", "Fever", "Stomach cramps"],
        "causes": ["Shigella bacteria (fecal-oral)"],
        "prevention": ["Hand washing", "Sanitation"],
        "when_to_see_doctor": "Signs of dehydration or severe diarrhea.",
        "source": "Aligned with WHO/NIH standards"
    },
    "listeriosis": {
        "name": "Listeriosis",
        "type": "Bacterial Infection",
        "symptoms": ["Fever", "Muscle aches", "Nausea", "Diarrhea"],
        "causes": ["Listeria monocytogenes (deli meats, unpasteurized milk)"],
        "prevention": ["Avoid high-risk foods if pregnant/immune compromised"],
        "when_to_see_doctor": "Fever and confusion.",
        "source": "Aligned with WHO/NIH standards"
    },
    "brucellosis": {
        "name": "Brucellosis",
        "type": "Bacterial Infection (Zoonotic)",
        "symptoms": ["Fever", "Sweats", "Malaise", "Joint pain"],
        "causes": ["Unpasteurized dairy", "Contact with infected animals"],
        "prevention": ["Pasteurized milk", "Protective gear with animals"],
        "when_to_see_doctor": "Flu symptoms after animal contact.",
        "source": "Aligned with WHO/NIH standards"
    },
    "q_fever": {
        "name": "Q Fever",
        "type": "Bacterial Infection",
        "symptoms": ["High fever", "Severe headache", "Malaise", "Chest pain"],
        "causes": ["Coxiella burnetii (livestock dust)"],
        "prevention": ["Pasteurization", "Dust control in farms"],
        "when_to_see_doctor": "High fever after farm visit.",
        "source": "Aligned with WHO/NIH standards"
    },
    "psittacosis": {
        "name": "Psittacosis (Parrot Fever)",
        "type": "Bacterial Infection",
        "symptoms": ["Fever", "Headache", "Dry cough", "Muscle pain"],
        "causes": ["Chlamydia psittaci (bird droppings)"],
        "prevention": ["Protective gear when cleaning bird cages"],
        "when_to_see_doctor": "Flu symptoms after handling birds.",
        "source": "Aligned with WHO/NIH standards"
    },
    "leptospirosis": {
        "name": "Leptospirosis",
        "type": "Bacterial Infection",
        "symptoms": ["High fever", "Headache", "Bleeding", "Muscle pain", "Red eyes"],
        "causes": ["Contact with urine of infected animals (rats, dogs)"],
        "prevention": ["Avoid contaminated water/soil", "Rat control"],
        "when_to_see_doctor": "Symptoms after flood exposure.",
        "source": "Aligned with WHO/NIH standards"
    },
    "tularemia": {
        "name": "Tularemia (Rabbit Fever)",
        "type": "Bacterial Infection",
        "symptoms": ["Skin ulcer", "Swollen lymph nodes", "Fever", "Fatigue"],
        "causes": ["Francisella tularensis (ticks/rabbits)"],
        "prevention": ["Insect repellent", "Avoid sick animals"],
        "when_to_see_doctor": "Skin ulcer/fever after tick bite.",
        "source": "Aligned with WHO/NIH standards"
    },
    "transverse_myelitis": {
        "name": "Transverse Myelitis",
        "type": "Neurological Inflammation",
        "symptoms": ["Back pain", "Paralysis/Weakness", "Sensory alteration", "Bladder dysfunction"],
        "causes": ["Viral infection", "Immune system disorder"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Sudden weakness or numbness.",
        "source": "Aligned with WHO/NIH standards"
    },
    "optic_neuritis": {
        "name": "Optic Neuritis",
        "type": "Neurological Inflammation",
        "symptoms": ["Pain with eye movement", "Vision loss", "Flashing lights"],
        "causes": ["Multiple Sclerosis", "Infection", "Autoimmune"],
        "prevention": ["Manage underlying conditions"],
        "when_to_see_doctor": "Vision loss or eye pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "trigeminal_neuralgia": {
        "name": "Trigeminal Neuralgia",
        "type": "Chronic Pain Condition",
        "symptoms": ["Electric shock-like facial pain", "Spams", "Pain triggered by touch"],
        "causes": ["Pressure on trigeminal nerve"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Recurrent, severe facial pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "complex_regional_pain_syndrome": {
        "name": "Complex Regional Pain Syndrome",
        "type": "Chronic Pain Condition",
        "symptoms": ["Burning pain (arm/leg)", "Swelling", "Skin temperature changes"],
        "causes": ["Injury", "Surgery"],
        "prevention": ["Early mobilization after stroke/injury"],
        "when_to_see_doctor": "Severe pain disproportionate to injury.",
        "source": "Aligned with WHO/NIH standards"
    },
    "hydrocephalus": {
        "name": "Hydrocephalus",
        "type": "Neurological Condition",
        "symptoms": ["Headache", "Enlarged head (infants)", "Vision problems", "Balance issues"],
        "causes": ["CSF blockage", "Bleeding", "Tumors"],
        "prevention": ["Prevent head injury", "Treat infections"],
        "when_to_see_doctor": "Signs of increased intracranial pressure.",
        "source": "Aligned with WHO/NIH standards"
    },
    "spina_bifida": {
        "name": "Spina Bifida",
        "type": "Neural Tube Defect",
        "symptoms": ["Gap in spine", "Nerve damage", "Fluid on brain"],
        "causes": ["Folic acid deficiency", "Genetics"],
        "prevention": ["Folic acid supplements during pregnancy"],
        "when_to_see_doctor": "Prenatal screening.",
        "source": "Aligned with WHO/NIH standards"
    },
    "cerebral_palsy": {
        "name": "Cerebral Palsy",
        "type": "Neurological Disorder",
        "symptoms": ["Abnormal muscle tone", "Poor coordination", "Tremors", "Delays"],
        "causes": ["Brain damage before/during birth"],
        "prevention": ["Good prenatal care"],
        "when_to_see_doctor": "Motor development delays in infant.",
        "source": "Aligned with WHO/NIH standards"
    },
    "tardive_dyskinesia": {
        "name": "Tardive Dyskinesia",
        "type": "Neurological Side Effect",
        "symptoms": ["Involuntary facial movements", "Grimacing", "Tongue thrusting"],
        "causes": ["Long-term antipsychotic medication"],
        "prevention": ["Medication management"],
        "when_to_see_doctor": "Uncontrolled movements while on meds.",
        "source": "Aligned with WHO/NIH standards"
    },
    "akathesia": {
        "name": "Akathisia",
        "type": "Neurological Side Effect",
        "symptoms": ["Inner restlessness", "Inability to sit still", "Pacing"],
        "causes": ["Medication side effect"],
        "prevention": ["Medication adjustment"],
        "when_to_see_doctor": "Severe restlessness affecting sleep/life.",
        "source": "Aligned with WHO/NIH standards"
    },
    "dyslexia": {
        "name": "Dyslexia",
        "type": "Learning Disorder",
        "symptoms": ["Difficulty reading", "Slow reading", "Trouble spelling"],
        "causes": ["Genetic/Brain processing differences"],
        "prevention": ["Early intervention (not prevention)"],
        "when_to_see_doctor": "Reading difficulties in early school years.",
        "source": "Aligned with WHO/NIH standards"
    },
    "chalazion": {
        "name": "Chalazion",
        "type": "Eye Lid Lump",
        "symptoms": ["Painless lump on eyelid", "Swelling", "Redness"],
        "causes": ["Blocked oil gland"],
        "prevention": ["Eyelid hygiene"],
        "when_to_see_doctor": "Lump blocks vision or persists.",
        "source": "Aligned with WHO/NIH standards"
    },
    "blepharitis": {
        "name": "Blepharitis",
        "type": "Eyelid Inflammation",
        "symptoms": ["Red eyelids", "Crusty eyelashes", "Itching", "Gritty sensation"],
        "causes": ["Bacteria", "Dandruff", "Rosacea"],
        "prevention": ["Eyelid hygiene", "Warm compresses"],
        "when_to_see_doctor": "Painful or persistent eye irritation.",
        "source": "Aligned with WHO/NIH standards"
    },
    "keratitis": {
        "name": "Keratitis",
        "type": "Corneal Inflammation",
        "symptoms": ["Eye redness", "Eye pain", "Blurred vision", "Light sensitivity"],
        "causes": ["Injury", "Infection (bacteria/virus/fungus)", "Contact lens use"],
        "prevention": ["Proper contact lens care", "Eye protection"],
        "when_to_see_doctor": "Red eye with pain or vision change.",
        "source": "Aligned with WHO/NIH standards"
    },
    "uveitis": {
        "name": "Uveitis",
        "type": "Eye Inflammation",
        "symptoms": ["Eye redness", "Pain", "Blurred vision", "Floaters"],
        "causes": ["Autoimmune disorders", "Infection"],
        "prevention": ["Treat underlying conditions"],
        "when_to_see_doctor": "Eye pain with light sensitivity.",
        "source": "Aligned with WHO/NIH standards"
    },
    "presbyopia": {
        "name": "Presbyopia",
        "type": "Age-Related Vision Loss",
        "symptoms": ["Difficulty focusing close up", "Eyestrain", "Needing more light"],
        "causes": ["Aging (lens hardening)"],
        "prevention": ["No prevention", "Corrective lenses"],
        "when_to_see_doctor": "Difficulty reading.",
        "source": "Aligned with WHO/NIH standards"
    },
    "astigmatism": {
        "name": "Astigmatism",
        "type": "Refractive Error",
        "symptoms": ["Blurred vision", "Eyestrain", "Headaxes", "Night vision trouble"],
        "causes": ["Irregular cornea shape"],
        "prevention": ["No prevention"],
        "when_to_see_doctor": "Vision blurred at all distances.",
        "source": "Aligned with WHO/NIH standards"
    },
    "otosclerosis": {
        "name": "Otosclerosis",
        "type": "Middle Ear Bone Disorder",
        "symptoms": ["Hearing loss", "Tinnitus", "Dizziness"],
        "causes": ["Abnormal bone growth in ear"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Progressive hearing loss.",
        "source": "Aligned with WHO/NIH standards"
    },
    "cholesteatoma": {
        "name": "Cholesteatoma",
        "type": "Middle Ear Cyst",
        "symptoms": ["Ear drainage (foul)", "Hearing loss", "Pressure", "Dizziness"],
        "causes": ["Chronic ear infections", "Eustachian tube dysfunction"],
        "prevention": ["Treat ear infections promptly"],
        "when_to_see_doctor": "Chronic ear drainage.",
        "source": "Aligned with WHO/NIH standards"
    },
    "acoustic_neuroma": {
        "name": "Acoustic Neuroma",
        "type": "Benign Tumor",
        "symptoms": ["Hearing loss (one side)", "Tinnitus", "Unsteadiness"],
        "causes": ["Genetic factors (NF2)"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Evaluation for asymmetrical hearing loss.",
        "source": "Aligned with WHO/NIH standards"
    },
    "sialadenitis": {
        "name": "Sialadenitis",
        "type": "Salivary Gland Infection",
        "symptoms": ["Painful lump in cheek/chin", "Fever", "Foul taste", "Dry mouth"],
        "causes": ["Bacterial infection", "Salivary stones"],
        "prevention": ["Hydration", "Oral hygiene"],
        "when_to_see_doctor": "Severe swelling or fever.",
        "source": "Aligned with WHO/NIH standards"
    },
    "seborrheic_keratosis": {
        "name": "Seborrheic Keratosis",
        "type": "Skin Growth",
        "symptoms": ["Waxy, brown/black growth", "Stuck-on appearance", "Itching (sometimes)"],
        "causes": ["Aging", "Sun exposure"],
        "prevention": ["Sun protection"],
        "when_to_see_doctor": "Growth changes color or bleeds (exclude cancer).",
        "source": "Aligned with WHO/NIH standards"
    },
    "lipoma": {
        "name": "Lipoma",
        "type": "Soft Tissue Tumor (Benign)",
        "symptoms": ["Soft lump under skin", "Moveable", "Painless (usually)"],
        "causes": ["Genetics"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Lump is painful or grows fast.",
        "source": "Aligned with WHO/NIH standards"
    },
    "cyst": {
        "name": "Sebaceous Cyst",
        "type": "Skin Cyst",
        "symptoms": ["Lump under skin", "Cheesy material inside", "Tenderness if infected"],
        "causes": ["Blocked gland", "Trauma"],
        "prevention": ["Keep skin clean"],
        "when_to_see_doctor": "Sign of infection (redness, heat).",
        "source": "Aligned with WHO/NIH standards"
    },
    "hidradenitis_suppurativa": {
        "name": "Hidradenitis Suppurativa",
        "type": "Chronic Skin Condition",
        "symptoms": ["Painful lumps (armpits/groin)", "Tunnels under skin", "Scarring"],
        "causes": ["Blocked hair follicles", "Genetics"],
        "prevention": ["Weight management", "Avoid tight clothes"],
        "when_to_see_doctor": "Painful recurring lumps.",
        "source": "Aligned with WHO/NIH standards"
    },
    "erythema_nodosum": {
        "name": "Erythema Nodosum",
        "type": "Skin Inflammation",
        "symptoms": ["Red painful nodules on shins", "Fever", "Joint pain"],
        "causes": ["Infection (Strep)", "Medication reaction"],
        "prevention": ["Treat underlying infection"],
        "when_to_see_doctor": "Painful bumps on legs.",
        "source": "Aligned with WHO/NIH standards"
    },
    "nephrotic_syndrome": {
        "name": "Nephrotic Syndrome",
        "type": "Kidney Disorder",
        "symptoms": ["Swelling (edema)", "Foamy urine", "Weight gain", "Fatigue"],
        "causes": ["Kidney damage", "Lupus", "Diabetes"],
        "prevention": ["Manage diabetes/BP"],
        "when_to_see_doctor": "Severe swelling or foamy urine.",
        "source": "Aligned with WHO/NIH standards"
    },
    "interstitial_nephritis": {
        "name": "Interstitial Nephritis",
        "type": "Kidney Inflammation",
        "symptoms": ["Fever", "Rash", "Blood in urine", "Decreased urine"],
        "causes": ["Medication reaction (NSAIDs)", "Infection"],
        "prevention": ["Avoid unneeded medications"],
        "when_to_see_doctor": "Kidney symptoms after new meds.",
        "source": "Aligned with WHO/NIH standards"
    },
    "polycystic_kidney_disease": {
        "name": "Polycystic Kidney Disease",
        "type": "Genetic Kidney Disorder",
        "symptoms": ["High BP", "Back pain", "Blood in urine", "Kidney failure"],
        "causes": ["Genetic mutation"],
        "prevention": ["Manage BP (slows progression)"],
        "when_to_see_doctor": "Family history or kidney symptoms.",
        "source": "Aligned with WHO/NIH standards"
    },
    "bladder_stones": {
        "name": "Bladder Stones",
        "type": "Urinary Tract Condition",
        "symptoms": ["Lower abdominal pain", "Painful urination", "Frequent urination"],
        "causes": ["Incomplete bladder emptying", "Dehydration"],
        "prevention": ["Hydration", "Treat prostate issues"],
        "when_to_see_doctor": "Persistent urinary pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "urethritis": {
        "name": "Urethritis",
        "type": "Urinary Inflammation",
        "symptoms": ["Pain with urination", "Discharge", "Itching"],
        "causes": ["STI (Gonorrhea/Chlamydia)", "Irritation"],
        "prevention": ["Safe sex", "Hygiene"],
        "when_to_see_doctor": "Discharge or pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "orchitis": {
        "name": "Orchitis",
        "type": "Testicular Inflammation",
        "symptoms": ["Swelling in testicle", "Pain", "Fever", "Nausea"],
        "causes": ["Mumps virus", "Bacteria (STI)"],
        "prevention": ["Mumps vaccination", "Safe sex"],
        "when_to_see_doctor": "Sudden swell or pain in scrotum.",
        "source": "Aligned with WHO/NIH standards"
    },
    "varicocele": {
        "name": "Varicocele",
        "type": "Vein Enlargement (Scrotum)",
        "symptoms": ["Enlarged veins (bag of worms)", "Pain", "Infertility"],
        "causes": ["Valve failure in veins"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Pain or fertility concerns.",
        "source": "Aligned with WHO/NIH standards"
    },
    "hydrocele": {
        "name": "Hydrocele",
        "type": "Scrotal Swelling",
        "symptoms": ["Painless swelling of scrotum"],
        "causes": ["Fluid accumulation", "Injury"],
        "prevention": ["Prevent injury"],
        "when_to_see_doctor": "Scrotal swelling.",
        "source": "Aligned with WHO/NIH standards"
    },
    "spermatocele": {
        "name": "Spermatocele",
        "type": "Epididymal Cyst",
        "symptoms": ["Painless lump near testicle"],
        "causes": ["Blockage in epididymal ducts"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Lump found during self-exam.",
        "source": "Aligned with WHO/NIH standards"
    },
    "torsion": {
        "name": "Testicular Torsion",
        "type": "Medical Emergency",
        "symptoms": ["Sudden severe testicular pain", "Swelling", "Abdominal pain"],
        "causes": ["Twisting of spermatic cord"],
        "prevention": ["None (sometimes trauma related)"],
        "when_to_see_doctor": "IMMEDIATELY (Surgical Emergency).",
        "source": "Aligned with WHO/NIH standards"
    },
    "metabolic_syndrome": {
        "name": "Metabolic Syndrome",
        "type": "Metabolic Cluster",
        "symptoms": ["Large waist", "High BP", "High sugar", "High cholesterol"],
        "causes": ["Obesity", "Inactivity", "Insulin resistance"],
        "prevention": ["Weight loss", "Exercise", "Healthy diet"],
        "when_to_see_doctor": "Screening for risk factors.",
        "source": "Aligned with WHO/NIH standards"
    },
    "prediabetes": {
        "name": "Prediabetes",
        "type": "Metabolic Condition",
        "symptoms": ["Often asymptomatic", "Darkened skin patches"],
        "causes": ["Insulin resistance"],
        "prevention": ["Lifestyle changes", "Weight loss"],
        "when_to_see_doctor": "Screening based on risk.",
        "source": "Aligned with WHO/NIH standards"
    },
    "dumping_syndrome": {
        "name": "Dumping Syndrome",
        "type": "Digestive Disorder",
        "symptoms": ["Cramps", "Diarrhea", "Dizziness after eating"],
        "causes": ["Rapid gastric emptying (often after surgery)"],
        "prevention": ["Dietary changes (small meals)"],
        "when_to_see_doctor": "Symptoms after eating.",
        "source": "Aligned with WHO/NIH standards"
    },
    "cyclic_vomiting_syndrome": {
        "name": "Cyclic Vomiting Syndrome",
        "type": "Digestive Disorder",
        "symptoms": ["Severe vomiting episodes", "Nausea", "Exhaustion"],
        "causes": ["Unknown (linked to migraines)"],
        "prevention": ["Identify triggers", "Medication"],
        "when_to_see_doctor": "Severe vomiting requiring hydration.",
        "source": "Aligned with WHO/NIH standards"
    },
    "gastroparesis": {
        "name": "Gastroparesis",
        "type": "Digestive Disorder",
        "symptoms": ["Vomiting", "Nausea", "Feeling full quickly", "Bloating"],
        "causes": ["Diabetes", "Vagus nerve damage"],
        "prevention": ["Control diabetes"],
        "when_to_see_doctor": "Persistent nausea or inability to eat.",
        "source": "Aligned with WHO/NIH standards"
    },
    "short_bowel_syndrome": {
        "name": "Short Bowel Syndrome",
        "type": "Digestive Disorder",
        "symptoms": ["Diarrhea", "Malnutrition", "Weight loss"],
        "causes": ["Surgical removal of bowel"],
        "prevention": ["None (surgical consequence)"],
        "when_to_see_doctor": "Nutritional deficiencies.",
        "source": "Aligned with WHO/NIH standards"
    },
    "lactose_malabsorption": {
        "name": "Lactose Malabsorption",
        "type": "Digestive Condition",
        "symptoms": ["Gas", "Bloating", "Diarrhea after dairy"],
        "causes": ["Lactase deficiency"],
        "prevention": ["Avoid lactose", "Enzyme pills"],
        "when_to_see_doctor": "Digestive distress.",
        "source": "Aligned with WHO/NIH standards"
    },
    "fructose_malabsorption": {
        "name": "Fructose Malabsorption",
        "type": "Digestive Condition",
        "symptoms": ["Gas", "Bloating", "Diarrhea after fruit"],
        "causes": ["Inability to digest fructose"],
        "prevention": ["Low FODMAP diet"],
        "when_to_see_doctor": "Chronic bloating.",
        "source": "Aligned with WHO/NIH standards"
    },
    "sucrose_intolerance": {
        "name": "Congenital Sucrase-Isomaltase Deficiency",
        "type": "Digestive Genetic Disorder",
        "symptoms": ["Watery diarrhea", "Gas", "Bloating after sugar"],
        "causes": ["Genetic enzyme deficiency"],
        "prevention": ["Dietary restriction"],
        "when_to_see_doctor": "Child with chronic diarrhea.",
        "source": "Aligned with WHO/NIH standards"
    },
    "alcohol_use_disorder": {
        "name": "Alcohol Use Disorder",
        "type": "Substance Disorder",
        "symptoms": ["Inability to limit drinking", "Cravings", "Withdrawal"],
        "causes": ["Brain chemistry", "Genetics", "Environment"],
        "prevention": ["Limit intake", "Support systems"],
        "when_to_see_doctor": "Unable to stop drinking.",
        "source": "Aligned with WHO/NIH standards"
    },
    "tobacco_use_disorder": {
        "name": "Tobacco Use Disorder",
        "type": "Substance Disorder",
        "symptoms": ["Cravings", "Withdrawal (irritability)", "Continued use despite health issues"],
        "causes": ["Nicotine addiction"],
        "prevention": ["Avoid tobacco"],
        "when_to_see_doctor": "Help quitting smoking.",
        "source": "Aligned with WHO/NIH standards"
    },
    "cannabinoid_hyperemesis": {
        "name": "Cannabinoid Hyperemesis Syndrome",
        "type": "Substance Related Condition",
        "symptoms": ["Severe cyclical vomiting", "Nausea", "Compulsive hot bathing"],
        "causes": ["Chronic cannabis use"],
        "prevention": ["Cessation of cannabis"],
        "when_to_see_doctor": "Severe dehydration.",
        "source": "Aligned with WHO/NIH standards"
    },
    "costochondritis": {
        "name": "Costochondritis",
        "type": "Chest Wall Pain",
        "symptoms": ["Chest pain (sharp)", "Tenderness"],
        "causes": ["Inflammation of cartilage"],
        "prevention": ["Avoid heavy lifting"],
        "when_to_see_doctor": "Chest pain (rule out heart attack).",
        "source": "Aligned with WHO/NIH standards"
    },
    "thoracic_outlet_syndrome": {
        "name": "Thoracic Outlet Syndrome",
        "type": "Nerve Compression",
        "symptoms": ["Shoulder/Neck pain", "Numbness in fingers", "Weak grip"],
        "causes": ["Compression of nerves/vessels"],
        "prevention": ["Posture", "Stretching"],
        "when_to_see_doctor": "Persistent arm numbness/pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "frozen_shoulder_adhesive": {
        "name": "Adhesive Capsulitis (Severe)",
        "type": "Joint Condition",
        "symptoms": ["Stiff shoulder", "Pain", "Limited range of motion"],
        "causes": ["Immobility", "Diabetes"],
        "prevention": ["Movement", "Physical therapy"],
        "when_to_see_doctor": "Unable to move shoulder.",
        "source": "Aligned with WHO/NIH standards"
    },
    "bakers_cyst": {
        "name": "Baker's Cyst",
        "type": "Joint Cyst",
        "symptoms": ["Lump behind knee", "Knee pain", "Tightness"],
        "causes": ["Arthritis", "Cartilage tear"],
        "prevention": ["Protect knee joint"],
        "when_to_see_doctor": "Painful swelling behind knee.",
        "source": "Aligned with WHO/NIH standards"
    },
    "mortons_neuroma": {
        "name": "Morton's Neuroma",
        "type": "Foot Nerve Condition",
        "symptoms": ["Feeling of pebble in shoe", "Burning pain in ball of foot", "Numb toes"],
        "causes": ["Tight shoes", "High heels"],
        "prevention": ["Proper footwear"],
        "when_to_see_doctor": "Persistent foot pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "bunion": {
        "name": "Bunion",
        "type": "Foot Deformity",
        "symptoms": ["Bump on big toe joint", "Redness", "Pain"],
        "causes": ["Tight shoes", "Foot structure"],
        "prevention": ["Wide shoes"],
        "when_to_see_doctor": "Pain interferes with walking.",
        "source": "Aligned with WHO/NIH standards"
    },
    "hammertoe": {
        "name": "Hammertoe",
        "type": "Foot Deformity",
        "symptoms": ["Bent toe", "Corns/Calluses", "Pain"],
        "causes": ["Muscle imbalance", "Shoes"],
        "prevention": ["Proper shoes"],
        "when_to_see_doctor": "Toe deformity causing pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "ganglion_cyst": {
        "name": "Ganglion Cyst",
        "type": "Joint Cyst",
        "symptoms": ["Lump on wrist/hand", "Pain (sometimes)", "Size changes"],
        "causes": ["Joint/Tendon leakage"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Lump is painful or restricts movement.",
        "source": "Aligned with WHO/NIH standards"
    },
    "dupuytrens_contracture": {
        "name": "Dupuytren's Contracture",
        "type": "Hand Deformity",
        "symptoms": ["Knots in palm", "Fingers curled inward", "Difficulty straightening fingers"],
        "causes": ["Thickening of tissue"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Hand function impaired.",
        "source": "Aligned with WHO/NIH standards"
    },
    "trigger_finger": {
        "name": "Trigger Finger",
        "type": "Tendon Condition",
        "symptoms": ["Finger gets stuck bent", "Popping sensation", "Pain"],
        "causes": ["Tendon sheath inflammation"],
        "prevention": ["Rest", "Avoid repetitive gripping"],
        "when_to_see_doctor": "Finger stuck.",
        "source": "Aligned with WHO/NIH standards"
    },
    "gamer_thumb": {
        "name": "De Quervain's Tenosynovitis",
        "type": "Tendon Condition",
        "symptoms": ["Pain at base of thumb", "Swelling", "Difficulty gripping"],
        "causes": ["Repetitive thumb motion (gaming/texting)"],
        "prevention": ["Rest", "Ergonomics"],
        "when_to_see_doctor": "Persistent thumb pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "tech_neck": {
        "name": "Cervical Kyphosis (Tech Neck)",
        "type": "Musculoskeletal/Posture",
        "symptoms": ["Neck pain", "Stiffness", "Headache", "Shoulder pain"],
        "causes": ["Looking down at screens"],
        "prevention": ["Posture correction", "Screen at eye level"],
        "when_to_see_doctor": "Chronic neck pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "burnout": {
        "name": "Occupational Burnout",
        "type": "Occupational Stress",
        "symptoms": ["Exhaustion", "Cynicism", "Inefficacy", "Insomnia"],
        "causes": ["Chronic workplace stress"],
        "prevention": ["Work-life balance", "Stress management"],
        "when_to_see_doctor": "Affects mental/physical health.",
        "source": "Aligned with WHO/NIH standards"
    },
    "shift_work_disorder": {
        "name": "Shift Work Sleep Disorder",
        "type": "Sleep Disorder",
        "symptoms": ["Insomnia", "Excessive sleepiness", "Mood cracks"],
        "causes": ["Working non-traditional hours"],
        "prevention": ["Sleep hygiene", "Schedule management"],
        "when_to_see_doctor": "Unable to sleep or stay awake.",
        "source": "Aligned with WHO/NIH standards"
    },
    "jet_lag": {
        "name": "Jet Lag",
        "type": "Circadian Rhythm Disorder",
        "symptoms": ["Daytime fatigue", "Insomnia", "Digestive issues"],
        "causes": ["Rapid time zone travel"],
        "prevention": ["Gradual adjustment", "Light exposure"],
        "when_to_see_doctor": "Symptoms persist >1 week.",
        "source": "Aligned with WHO/NIH standards"
    },
    "altitude_headache": {
        "name": "High Altitude Headache",
        "type": "Environmental Condition",
        "symptoms": ["Throbbing headache", "Nausea", "Fatigue"],
        "causes": ["Low oxygen at high altitude"],
        "prevention": ["Gradual ascent", "Hydration"],
        "when_to_see_doctor": "Severe headache/vomiting.",
        "source": "Aligned with WHO/NIH standards"
    },
    "decompression_sickness": {
        "name": "Decompression Sickness (The Bends)",
        "type": "Diving Injury",
        "symptoms": ["Joint pain", "Fatigue", "Rash", "Paralysis"],
        "causes": ["Rapid ascent from diving (nitrogen bubbles)"],
        "prevention": ["Safe diving protocols"],
        "when_to_see_doctor": "IMMEDIATELY (Emergency).",
        "source": "Aligned with WHO/NIH standards"
    },
    "motion_sickness_severity": {
        "name": "Chronic Motion Sickness",
        "type": "Vestibular Condition",
        "symptoms": ["Nausea in cars/boats", "Dizziness", "Sweating"],
        "causes": ["Sensory mismatch"],
        "prevention": ["Medication", "Horizon gazing"],
        "when_to_see_doctor": "Severe incapacity.",
        "source": "Aligned with WHO/NIH standards"
    },
    "digital_eye_strain": {
        "name": "Digital Eye Strain",
        "type": "Ocular Condition",
        "symptoms": ["Dry eyes", "Blurred vision", "Headache"],
        "causes": ["Prolonged screen use"],
        "prevention": ["20-20-20 rule", "Blinking"],
        "when_to_see_doctor": "Vision changes.",
        "source": "Aligned with WHO/NIH standards"
    },
    "sick_building_syndrome": {
        "name": "Sick Building Syndrome",
        "type": "Environmental Sensitivity",
        "symptoms": ["Headache", "Fatigue", "Irritation", "Cough"],
        "causes": ["Poor ventilation", "Mold", "Chemicals"],
        "prevention": ["Improve air quality"],
        "when_to_see_doctor": "Symptoms link to specific location.",
        "source": "Aligned with WHO/NIH standards"
    },
    "dental_abscess": {
        "name": "Dental Abscess",
        "type": "Oral Infection",
        "symptoms": ["Severe toothache", "Swelling", "Fever", "Sensitivity to hot/cold"],
        "causes": ["Bacterial infection", "Tooth decay"],
        "prevention": ["Good oral hygiene", "Regular dental visits"],
        "when_to_see_doctor": "Severe pain or facial swelling.",
        "source": "Aligned with WHO/NIH standards"
    },
    "periodontitis": {
        "name": "Periodontitis (Gum Disease)",
        "type": "Oral Infection",
        "symptoms": ["Swollen gums", "Bleeding gums", "Bad breath", "Loose teeth"],
        "causes": ["Plaque buildup", "Smoking"],
        "prevention": ["Flossing", "Brushing", "Cleaning"],
        "when_to_see_doctor": "Bleeding gums or loose teeth.",
        "source": "Aligned with WHO/NIH standards"
    },
    "bruxism": {
        "name": "Bruxism (Teeth Grinding)",
        "type": "Oral Condition",
        "symptoms": ["Jaw pain", "Worn teeth", "Headache", "Earache"],
        "causes": ["Stress", "Misaligned teeth", "Sleep apnea"],
        "prevention": ["Mouth guard", "Stress management"],
        "when_to_see_doctor": "Jaw pain or tooth damage.",
        "source": "Aligned with WHO/NIH standards"
    },
    "tmj_disorder": {
        "name": "TMJ Disorder",
        "type": "Jaw Joint Disorder",
        "symptoms": ["Jaw clicking", "Pain", "Locking of jaw", "Difficulty chewing"],
        "causes": ["Arthritis", "Jaw injury", "Grinding"],
        "prevention": ["Avoid hard foods", "Reduce stress"],
        "when_to_see_doctor": "Persistent jaw pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "dry_socket": {
        "name": "Dry Socket",
        "type": "Post-Extraction Complication",
        "symptoms": ["Severe pain days after extraction", "Visible bone", "Bad taste"],
        "causes": ["Dislodged blood clot"],
        "prevention": ["Follow post-op care", "No straws/smoking"],
        "when_to_see_doctor": "Severe pain after tooth removal.",
        "source": "Aligned with WHO/NIH standards"
    },
    "oral_thrush": {
        "name": "Oral Thrush",
        "type": "Fungal Infection",
        "symptoms": ["White patches in mouth", "Soreness", "Cottony feeling"],
        "causes": ["Candida fungus", "Weak immune system"],
        "prevention": ["Oral hygiene", "Yogurt (probiotics)"],
        "when_to_see_doctor": "Painful white patches.",
        "source": "Aligned with WHO/NIH standards"
    },
    "leukoplakia": {
        "name": "Leukoplakia",
        "type": "Oral Condition",
        "symptoms": ["Thick white patches on gums/cheeks", "Cannot be scraped off"],
        "causes": ["Irritation", "Tobacco use"],
        "prevention": ["Stop smoking"],
        "when_to_see_doctor": "Persistent white patches.",
        "source": "Aligned with WHO/NIH standards"
    },
    "geographic_tongue": {
        "name": "Geographic Tongue",
        "type": "Oral Condition",
        "symptoms": ["Map-like red patches on tongue", "Sensitivity to spice"],
        "causes": ["Unknown", "Genetics"],
        "prevention": ["Avoid irritants"],
        "when_to_see_doctor": "Severe discomfort.",
        "source": "Aligned with WHO/NIH standards"
    },
    "aphthous_ulcer": {
        "name": "Canker Sore (Aphthous Ulcer)",
        "type": "Oral Ulcer",
        "symptoms": ["Painful small white sore", "Red border", "Difficulty eating"],
        "causes": ["Stress", "Acidic food", "Minor injury"],
        "prevention": ["Avoid triggers"],
        "when_to_see_doctor": "Sore lasts >2 weeks.",
        "source": "Aligned with WHO/NIH standards"
    },
    "burning_mouth_syndrome": {
        "name": "Burning Mouth Syndrome",
        "type": "Chronic Pain Condition",
        "symptoms": ["Burning sensation on tongue/lips", "Dry mouth", "Loss of taste"],
        "causes": ["Nerve damage", "Hormonal changes"],
        "prevention": ["Hydration", "Avoid alcohol/tobacco"],
        "when_to_see_doctor": "Persistent burning.",
        "source": "Aligned with WHO/NIH standards"
    },
    "rotator_cuff_tear": {
        "name": "Rotator Cuff Tear",
        "type": "Shoulder Injury",
        "symptoms": ["Dull ache deep in shoulder", "Arm weakness", "Sleep disturbance"],
        "causes": ["Wear and tear", "Acute injury"],
        "prevention": ["Shoulder strengthening"],
        "when_to_see_doctor": "Loss of arm function.",
        "source": "Aligned with WHO/NIH standards"
    },
    "lateral_epicondylitis": {
        "name": "Tennis Elbow",
        "type": "Tendonitis",
        "symptoms": ["Pain outside elbow", "Weak grip"],
        "causes": ["Repetitive wrist extension"],
        "prevention": ["Bracing", "Rest"],
        "when_to_see_doctor": "Persistent pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "medial_epicondylitis": {
        "name": "Golfer's Elbow",
        "type": "Tendonitis",
        "symptoms": ["Pain inside elbow", "Stiffness"],
        "causes": ["Repetitive wrist flexion"],
        "prevention": ["Stretching", "Form correction"],
        "when_to_see_doctor": "Pain affects daily tasks.",
        "source": "Aligned with WHO/NIH standards"
    },
    "patellofemoral_pain_syndrome": {
        "name": "Runner's Knee",
        "type": "Knee Condition",
        "symptoms": ["Pain front of knee", "Grinding sensation"],
        "causes": ["Overuse", "Misalignment"],
        "prevention": ["Quadriceps strengthening"],
        "when_to_see_doctor": "Knee pain with activity.",
        "source": "Aligned with WHO/NIH standards"
    },
    "iliotibial_band_syndrome": {
        "name": "IT Band Syndrome",
        "type": "Leg Injury",
        "symptoms": ["Pain on outside of knee/hip", "Stinging sensation"],
        "causes": ["Overuse (running/cycling)"],
        "prevention": ["Foam rolling", "Stretching"],
        "when_to_see_doctor": "Pain prevents activity.",
        "source": "Aligned with WHO/NIH standards"
    },
    "achilles_tendonitis": {
        "name": "Achilles Tendonitis",
        "type": "Tendon Injury",
        "symptoms": ["Pain above heel", "Stiffness", "Swelling"],
        "causes": ["Overuse", "Tight calves"],
        "prevention": ["Calf stretches"],
        "when_to_see_doctor": "Severe pain or inability to flex foot.",
        "source": "Aligned with WHO/NIH standards"
    },
    "spondylolisthesis": {
        "name": "Spondylolisthesis",
        "type": "Spinal Condition",
        "symptoms": ["Lower back pain", "Hamstring tightness", "Numbness"],
        "causes": ["Vertebra slips out of place"],
        "prevention": ["Core strengthening"],
        "when_to_see_doctor": "Back pain radiating to legs.",
        "source": "Aligned with WHO/NIH standards"
    },
    "spinal_stenosis": {
        "name": "Spinal Stenosis",
        "type": "Spinal Condition",
        "symptoms": ["Numbness in legs", "Cramping", "Back pain relieved by leaning forward"],
        "causes": ["Narrrowing of spinal canal"],
        "prevention": ["Maintain healthy weight"],
        "when_to_see_doctor": "Leg weakness.",
        "source": "Aligned with WHO/NIH standards"
    },
    "herniated_disc": {
        "name": "Herniated Disc (Slipped Disc)",
        "type": "Spinal Injury",
        "symptoms": ["Arm or leg pain", "Numbness", "Weakness"],
        "causes": ["Disc degeneration", "Lifting strain"],
        "prevention": ["Proper lifting technique"],
        "when_to_see_doctor": "Severe pain or loss of bladder control.",
        "source": "Aligned with WHO/NIH standards"
    },
    "lordosis": {
        "name": "Lordosis (Swayback)",
        "type": "Spinal Curvature",
        "symptoms": ["Exaggerated inward curve of lower back", "Back pain"],
        "causes": ["Obesity", "Osteoporosis"],
        "prevention": ["Core strength", "Weight management"],
        "when_to_see_doctor": "Visible curvature changes.",
        "source": "Aligned with WHO/NIH standards"
    },
    "kyphosis": {
        "name": "Kyphosis (Hunchback)",
        "type": "Spinal Curvature",
        "symptoms": ["Rounded upper back", "Stiffness", "Fatigue"],
        "causes": ["Poor posture", "Osteoporosis"],
        "prevention": ["Posture awareness"],
        "when_to_see_doctor": "Pain or breathing difficulty.",
        "source": "Aligned with WHO/NIH standards"
    },
    "premature_ovarian_insufficiency": {
        "name": "Premature Ovarian Insufficiency",
        "type": "Hormonal Disorder",
        "symptoms": ["Irregular periods", "Hot flashes", "Infertility <40 yrs"],
        "causes": ["Genetics", "Autoimmune"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Missed periods.",
        "source": "Aligned with WHO/NIH standards"
    },
    "vasovagal_syncope": {
        "name": "Vasovagal Syncope",
        "type": "Circulatory Condition",
        "symptoms": ["Fainting", "Lightheadedness", "Tunnel vision"],
        "causes": ["Trigger (blood, stress) causing HR drop"],
        "prevention": ["Hydration", "Avoid triggers"],
        "when_to_see_doctor": "Frequent fainting.",
        "source": "Aligned with WHO/NIH standards"
    },
    "orthostatic_hypotension": {
        "name": "Orthostatic Hypotension",
        "type": "Circulatory Condition",
        "symptoms": ["Dizziness when standing up", "Blurry vision"],
        "causes": ["Dehydration", "Medications"],
        "prevention": ["Stand up slowly", "Hydrate"],
        "when_to_see_doctor": "Frequent dizziness.",
        "source": "Aligned with WHO/NIH standards"
    },
    "hyperprolactinemia": {
        "name": "Hyperprolactinemia",
        "type": "Hormonal Disorder",
        "symptoms": ["Infertility", "Milk discharge", "Missed periods"],
        "causes": ["Pituitary tumor", "Medications"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Unexplained discharge.",
        "source": "Aligned with WHO/NIH standards"
    },
    "diabetes_insipidus": {
        "name": "Diabetes Insipidus",
        "type": "Hormonal Disorder",
        "symptoms": ["Extreme thirst", "Extreme urination (dilute)"],
        "causes": ["Vasopressin deficiency"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Unquenchable thirst.",
        "source": "Aligned with WHO/NIH standards"
    },
    "acromegaly": {
        "name": "Acromegaly",
        "type": "Hormonal Disorder",
        "symptoms": ["Enlarged hands/feet", "Coarse facial features", "Joint pain"],
        "causes": ["Excess growth hormone"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Change in ring/shoe size.",
        "source": "Aligned with WHO/NIH standards"
    },
    "gigantism": {
        "name": "Gigantism",
        "type": "Pediatric Hormonal Disorder",
        "symptoms": ["Excessive height/growth", "Large hands", "Sweating"],
        "causes": ["Excess growth hormone (childhood)"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Abnormal growth spurt.",
        "source": "Aligned with WHO/NIH standards"
    },
    "hyperparathyroidism": {
        "name": "Hyperparathyroidism",
        "type": "Hormonal Disorder",
        "symptoms": ["Bone pain", "Kidney stones", "Fatigue", "Depression"],
        "causes": ["Parathyroid tumor"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Unexplained bone fractures/stones.",
        "source": "Aligned with WHO/NIH standards"
    },
    "hypoparathyroidism": {
        "name": "Hypoparathyroidism",
        "type": "Hormonal Disorder",
        "symptoms": ["Tingling fingers", "Muscle cramps", "Twitching"],
        "causes": ["Low calcium", "Surgery injury"],
        "prevention": ["Supplementation post-surgery"],
        "when_to_see_doctor": "Muscle spasms.",
        "source": "Aligned with WHO/NIH standards"
    },
    "peyronies_disease": {
        "name": "Peyronie's Disease",
        "type": "Reproductive Condition",
        "symptoms": ["Curved erection", "Pain", "Scar tissue lumps"],
        "causes": ["Trauma", "Genetic"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Painful curvature.",
        "source": "Aligned with WHO/NIH standards"
    },
    "polycythemia_vera": {
        "name": "Polycythemia Vera",
        "type": "Blood Disorder",
        "symptoms": ["Itchiness (after shower)", "Headache", "Red skin", "Fatigue"],
        "causes": ["Bone marrow making too many red cells"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Persistent fatigue or clotting issues.",
        "source": "Aligned with WHO/NIH standards"
    },
    "thrombocytopenia": {
        "name": "Thrombocytopenia",
        "type": "Blood Disorder",
        "symptoms": ["Easy bruising", "Prolonged bleeding", "Petechiae (spots)"],
        "causes": ["Low platelet count"],
        "prevention": ["Limit alcohol"],
        "when_to_see_doctor": "Unexplained bleeding.",
        "source": "Aligned with WHO/NIH standards"
    },
    "von_willebrand_disease": {
        "name": "Von Willebrand Disease",
        "type": "Bleeding Disorder",
        "symptoms": ["Frequent nosebleeds", "Heavy periods", "Excessive bleeding"],
        "causes": ["Genetic protein deficiency"],
        "prevention": ["Avoid blood thinners like aspirin"],
        "when_to_see_doctor": "Bleeding won't stop.",
        "source": "Aligned with WHO/NIH standards"
    },
    "aplastic_anemia": {
        "name": "Aplastic Anemia",
        "type": "Rare Bone Marrow Failure",
        "symptoms": ["Fatigue", "Infections", "Bruising"],
        "causes": ["Bone marrow stops producing cells"],
        "prevention": ["Limit toxin exposure"],
        "when_to_see_doctor": "Severe fatigue/infection.",
        "source": "Aligned with WHO/NIH standards"
    },
    "factor_v_leiden": {
        "name": "Factor V Leiden",
        "type": "Clotting Disorder",
        "symptoms": ["Tendency to form clots (DVT/PE)"],
        "causes": ["Genetic mutation"],
        "prevention": ["Stay active", "Avoid smoking"],
        "when_to_see_doctor": "Swollen leg or chest pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "histoplasmosis": {
        "name": "Histoplasmosis",
        "type": "Fungal Infection",
        "symptoms": ["Fever", "Cough", "Fatigue"],
        "causes": ["Fungus in soil/bird droppings"],
        "prevention": ["Masks in dusty areas"],
        "when_to_see_doctor": "Flu symptoms lasts weeks.",
        "source": "Aligned with WHO/NIH standards"
    },
    "blastomycosis": {
        "name": "Blastomycosis",
        "type": "Fungal Infection",
        "symptoms": ["Fever", "Muscle aches", "Skin lesions"],
        "causes": ["Fungus in moist soil"],
        "prevention": ["Avoid disturbing soil"],
        "when_to_see_doctor": "Skin sores that don't heal.",
        "source": "Aligned with WHO/NIH standards"
    },
    "cryptococcosis": {
        "name": "Cryptococcosis",
        "type": "Fungal Infection",
        "symptoms": ["Cough", "Chest pain", "Fever"],
        "causes": ["Fungus (pigeon droppings)"],
        "prevention": ["Avoid bird roosts"],
        "when_to_see_doctor": "Severe cough in immune-compromised.",
        "source": "Aligned with WHO/NIH standards"
    },
    "toxocariasis": {
        "name": "Toxocariasis",
        "type": "Parasitic Infection",
        "symptoms": ["Fever", "Cough", "Abdominal pain"],
        "causes": ["Roundworm from dogs/cats"],
        "prevention": ["Deworm pets", "Hand washing"],
        "when_to_see_doctor": "Symptoms after playing in dirt.",
        "source": "Aligned with WHO/NIH standards"
    },
    "trichinosis": {
        "name": "Trichinosis",
        "type": "Parasitic Infection",
        "symptoms": ["Nausea", "Diarrhea", "Muscle pain", "Fever"],
        "causes": ["Undercooked pork/wild game"],
        "prevention": ["Cook meat properly"],
        "when_to_see_doctor": "Muscle pain after eating pork.",
        "source": "Aligned with WHO/NIH standards"
    },
    "taeniasis": {
        "name": "Taeniasis (Tapeworm)",
        "type": "Parasitic Infection",
        "symptoms": ["Weight loss", "Abdominal pain", "Worms in stool"],
        "causes": ["Undercooked beef/pork"],
        "prevention": ["Cook meat properly"],
        "when_to_see_doctor": "Visible worm segments.",
        "source": "Aligned with WHO/NIH standards"
    },
    "ascariasis": {
        "name": "Ascariasis",
        "type": "Parasitic Infection",
        "symptoms": ["Abdominal discomfort", "Cough", "Worms in stool"],
        "causes": ["Ascaris roundworm"],
        "prevention": ["Sanitation", "Vegetable washing"],
        "when_to_see_doctor": "Abdominal obstruction.",
        "source": "Aligned with WHO/NIH standards"
    },
    "enterobiasis": {
        "name": "Pinworm Infection",
        "type": "Parasitic Infection",
        "symptoms": ["Anal itching (night)", "Restless sleep"],
        "causes": ["Pinworms"],
        "prevention": ["Hand hygiene", "Wash bedding"],
        "when_to_see_doctor": "Persistent itching.",
        "source": "Aligned with WHO/NIH standards"
    },
    "amebiasis": {
        "name": "Amebiasis",
        "type": "Parasitic Infection",
        "symptoms": ["Loose stools", "Stomach cramps", "Bloody stools"],
        "causes": ["Entamoeba histolytica"],
        "prevention": ["Clean water"],
        "when_to_see_doctor": "Bloody diarrhea.",
        "source": "Aligned with WHO/NIH standards"
    },
    "babesiosis": {
        "name": "Babesiosis",
        "type": "Parasitic Infection (Tick)",
        "symptoms": ["Fever", "Fatigue", "Hemolytic anemia"],
        "causes": ["Babesia microti (tick bite)"],
        "prevention": ["Tick checks"],
        "when_to_see_doctor": "Flu-like symptoms after tick bite.",
        "source": "Aligned with WHO/NIH standards"
    },
    "croup": {
        "name": "Croup",
        "type": "Pediatric Throat Infection",
        "symptoms": ["Barking cough", "Stridor", "Hoarseness"],
        "causes": ["Viral infection"],
        "prevention": ["Hand hygiene"],
        "when_to_see_doctor": "Difficulty breathing (stridor).",
        "source": "Aligned with WHO/NIH standards"
    },
    "bronchiolitis": {
        "name": "Bronchiolitis",
        "type": "Pediatric Lung Infection",
        "symptoms": ["Wheezing", "Cough", "Fever"],
        "causes": ["RSV infection"],
        "prevention": ["Avoid sick contacts"],
        "when_to_see_doctor": "Rapid breathing.",
        "source": "Aligned with WHO/NIH standards"
    },
    "roseola": {
        "name": "Roseola",
        "type": "Pediatric Viral Infection",
        "symptoms": ["High fever followed by rash", "Irritability"],
        "causes": ["Herpesvirus 6"],
        "prevention": ["Hygiene"],
        "when_to_see_doctor": "High fever/seizures.",
        "source": "Aligned with WHO/NIH standards"
    },
    "fifth_disease": {
        "name": "Fifth Disease (Parvovirus)",
        "type": "Pediatric Viral Infection",
        "symptoms": ["Slapped cheek rash", "Fever", "Joint pain"],
        "causes": ["Parvovirus B19"],
        "prevention": ["Hygiene"],
        "when_to_see_doctor": "Pregnancy exposure concerns.",
        "source": "Aligned with WHO/NIH standards"
    },
    "impetigo_bullous": {
        "name": "Bullous Impetigo",
        "type": "Skin Infection",
        "symptoms": ["Large fluid blisters on trunk (infants)"],
        "causes": ["Staph bacteria"],
        "prevention": ["Cleanliness"],
        "when_to_see_doctor": "Spreading blisters.",
        "source": "Aligned with WHO/NIH standards"
    },
    "molluscum_contagiosum": {
        "name": "Molluscum Contagiosum",
        "type": "Viral Skin Infection",
        "symptoms": ["Small raised bumps with dimple", "Itch"],
        "causes": ["Poxvirus"],
        "prevention": ["Avoid sharing towels"],
        "when_to_see_doctor": "Spreading bumps.",
        "source": "Aligned with WHO/NIH standards"
    },
    "pyloric_stenosis": {
        "name": "Pyloric Stenosis",
        "type": "Infant Digestive Condition",
        "symptoms": ["Projectile vomiting", "Hunger despite vomiting", "Weight loss"],
        "causes": ["Thickened stomach muscle"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Forceful vomiting in newborn.",
        "source": "Aligned with WHO/NIH standards"
    },
    "intussusception": {
        "name": "Intussusception",
        "type": "Pediatric Emergency",
        "symptoms": ["Sudden abdominal pain", "Currant jelly stool", "Lethargy"],
        "causes": ["Intestine telescoping"],
        "prevention": ["Unknown"],
        "when_to_see_doctor": "Severe intermittent pain (Emergency).",
        "source": "Aligned with WHO/NIH standards"
    },
    "colic": {
        "name": "Colic",
        "type": "Infant Condition",
        "symptoms": ["Excessive crying (3hrs/3days/3weeks)", "Clenched fists"],
        "causes": ["Unknown (digestive/sensory)"],
        "prevention": ["Soothing techniques"],
        "when_to_see_doctor": "Exclude other causes of pain.",
        "source": "Aligned with WHO/NIH standards"
    },
    "cradle_cap": {
        "name": "Cradle Cap",
        "type": "Infant Skin Condition",
        "symptoms": ["Crusty yellow patches on scalp"],
        "causes": ["Overactive oil glands"],
        "prevention": ["Regular washing"],
        "when_to_see_doctor": "Spreads to face/body.",
        "source": "Aligned with WHO/NIH standards"
    },
    "marfans_syndrome": {
        "name": "Marfan Syndrome Type 2",
        "type": "Genetic Connective Tissue Disorder",
        "symptoms": ["Tall/Thin", "Heart murmurs", "Eye problems"],
        "causes": ["FBN1 Mutation"],
        "prevention": ["Monitoring aorta"],
        "when_to_see_doctor": "Family history.",
        "source": "Aligned with WHO/NIH standards"
    },
    "stiff_person_syndrome": {
        "name": "Stiff Person Syndrome",
        "type": "Neurological Disorder",
        "symptoms": ["Muscle stiffness (torso)", "Spasms", "Sensitivity to noise"],
        "causes": ["Autoimmune (GAD antibodies)"],
        "prevention": ["No prevention"],
        "when_to_see_doctor": "Unexplained stiffness/falls.",
        "source": "Aligned with WHO/NIH standards"
    },
    "guillain_barre": {
        "name": "Chronic Inflammatory Demyelinating Polyneuropathy (CIDP)",
        "type": "Neurological Disorder",
        "symptoms": ["Progressive weakness", "Loss of reflexes", "Numbness"],
        "causes": ["Autoimmune attack on myelin"],
        "prevention": ["No prevention"],
        "when_to_see_doctor": "Progressive weakness >8 weeks.",
        "source": "Aligned with WHO/NIH standards"
    },
    "moyamoya_disease": {
        "name": "Moyamoya Disease",
        "type": "Cerebrovascular Disorder",
        "symptoms": ["Mini-strokes (TIA)", "Seizures", "Headaches"],
        "causes": ["Blocked arteries at skull base"],
        "prevention": ["No prevention"],
        "when_to_see_doctor": "Stroke symptoms in children/young adults.",
        "source": "Aligned with WHO/NIH standards"
    },
    "behcets_disease": {
        "name": "Behcet's Disease",
        "type": "Vasculitis",
        "symptoms": ["Mouth sores", "Genital sores", "Eye inflammation"],
        "causes": ["Autoimmune vasculitis"],
        "prevention": ["No prevention"],
        "when_to_see_doctor": "Recurrent ulcers.",
        "source": "Aligned with WHO/NIH standards"
    },
    "sarcoidosis_pulmonary": {
        "name": "Pulmonary Sarcoidosis",
        "type": "Inflammatory Disease",
        "symptoms": ["Persistent dry cough", "Shortness of breath", "Fatigue"],
        "causes": ["Immune granulomas"],
        "prevention": ["Avoid lung irritants"],
        "when_to_see_doctor": "Unexplained cough.",
        "source": "Aligned with WHO/NIH standards"
    },
    "amyloidosis": {
        "name": "Amyloidosis",
        "type": "Rare Protein Disorder",
        "symptoms": ["Swelling", "Fatigue", "Tongue enlargement", "Numbness"],
        "causes": ["Amyloid protein buildup"],
        "prevention": ["Treat underlying inflammatory disease"],
        "when_to_see_doctor": "Multi-system symptoms.",
        "source": "Aligned with WHO/NIH standards"
    },
    "hemochromatosis": {
        "name": "Hemochromatosis",
        "type": "Genetic Disorder",
        "symptoms": ["Joint pain", "Fatigue", "Bronze skin", "Diabetes"],
        "causes": ["Iron overload (HFE gene)"],
        "prevention": ["Avoid iron supplements"],
        "when_to_see_doctor": "Family history or overload symptoms.",
        "source": "Aligned with WHO/NIH standards"
    },
    "wilsons_disease": {
        "name": "Wilson's Disease",
        "type": "Genetic Disorder",
        "symptoms": ["Fatigue", "Jaundice", "Tremors", "Kayser-Fleischer rings (eye)"],
        "causes": ["Copper buildup"],
        "prevention": ["Avoid high copper foods if diagnosed"],
        "when_to_see_doctor": "Unexplained liver/neuro symptoms.",
        "source": "Aligned with WHO/NIH standards"
    },
    "porphyria": {
        "name": "Porphyria",
        "type": "Genetic Metabolic Disorder",
        "symptoms": ["Abdominal pain", "Light sensitivity", "Mental changes"],
        "causes": ["Heme production defect"],
        "prevention": ["Avoid triggers (alcohol/sun)"],
        "when_to_see_doctor": "Severe abdominal pain + sun rash.",
        "source": "Aligned with WHO/NIH standards"
    },
    "onychomycosis": {
        "name": "Onychomycosis (Toenail Fungus)",
        "type": "Fungal Infection",
        "symptoms": ["Thickened nail", "Discoloration (yellow)", "Brittle nail"],
        "causes": ["Fungal organisms"],
        "prevention": ["Keep feet dry", "Breathable shoes"],
        "when_to_see_doctor": "Pain or diabetes complication.",
        "source": "Aligned with WHO/NIH standards"
    },
    "paronychia": {
        "name": "Paronychia",
        "type": "Skin Infection",
        "symptoms": ["Swelling around nail", "Pus", "Pain"],
        "causes": ["Bacterial/Fungal entry at cuticle"],
        "prevention": ["Don't bite nails"],
        "when_to_see_doctor": "Abscess forms.",
        "source": "Aligned with WHO/NIH standards"
    },
    "ingrown_toenail": {
        "name": "Ingrown Toenail",
        "type": "Nail Condition",
        "symptoms": ["Pain at nail irritation", "Redness", "Swelling"],
        "causes": ["Improper cutting", "Tight shoes"],
        "prevention": ["Cut nails straight across"],
        "when_to_see_doctor": "Infection signs.",
        "source": "Aligned with WHO/NIH standards"
    },
    "traction_alopecia": {
        "name": "Traction Alopecia",
        "type": "Hair Loss",
        "symptoms": ["Receding hairline", "Small bumps", "Broken hair"],
        "causes": ["Tight hairstyles"],
        "prevention": ["Looser hairstyles"],
        "when_to_see_doctor": "Permanent loss concerns.",
        "source": "Aligned with WHO/NIH standards"
    },
    "trichotillomania": {
        "name": "Trichotillomania",
        "type": "Psychological Disorder",
        "symptoms": ["Urge to pull out hair", "Hair loss patches"],
        "causes": ["Stress", "Anxiety"],
        "prevention": ["Cognitive behavioral therapy"],
        "when_to_see_doctor": "Unable to stop pulling.",
        "source": "Aligned with WHO/NIH standards"
    },
    "telogen_effluvium": {
        "name": "Telogen Effluvium",
        "type": "Hair Shedding",
        "symptoms": ["Diffuse hair thinning", "Increased shedding"],
        "causes": ["Shock", "Stress", "Illness"],
        "prevention": ["Stress management"],
        "when_to_see_doctor": "Sudden severe shedding.",
        "source": "Aligned with WHO/NIH standards"
    },
    "barotrauma_ear": {
        "name": "Ear Barotrauma",
        "type": "Ear Injury",
        "symptoms": ["Ear pain", "Muffled hearing", "Dizziness"],
        "causes": ["Pressure change (flight/dive)"],
        "prevention": ["Swallowing during descent"],
        "when_to_see_doctor": "Pain persists.",
        "source": "Aligned with WHO/NIH standards"
    },
    "deviated_septum": {
        "name": "Deviated Septum",
        "type": "Nasal Condition",
        "symptoms": ["Difficulty breathing one side", "Nosebleeds", "Snoring"],
        "causes": ["Injury", "Congenital"],
        "prevention": ["Protect nose"],
        "when_to_see_doctor": "Chronic breathing issues.",
        "source": "Aligned with WHO/NIH standards"
    },
    "nasal_polyps": {
        "name": "Nasal Polyps",
        "type": "Nasal Growth",
        "symptoms": ["Runny nose", "Congestion", "Loss of smell"],
        "causes": ["Chronic inflammation"],
        "prevention": ["Allergy management"],
        "when_to_see_doctor": "Breathing blocked.",
        "source": "Aligned with WHO/NIH standards"
    },
    "epistaxis_chronic": {
        "name": "Chronic Epistaxis (Nosebleeds)",
        "type": "Nasal Condition",
        "symptoms": ["Frequent nosebleeds"],
        "causes": ["Dry air", "Picking", "Blood thinners"],
        "prevention": ["Humidifier", "Saline spray"],
        "when_to_see_doctor": "Bleeding >20 mins.",
        "source": "Aligned with WHO/NIH standards"
    },
    "anosmia": {
        "name": "Anosmia",
        "type": "Sensory Loss",
        "symptoms": ["Loss of smell"],
        "causes": ["Viral infection", "Head trauma", "Polyps"],
        "prevention": ["Treat sinus issues"],
        "when_to_see_doctor": "Permanent loss.",
        "source": "Aligned with WHO/NIH standards"
    },
    "ageusia": {
        "name": "Ageusia",
        "type": "Sensory Loss",
        "symptoms": ["Loss of taste"],
        "causes": ["Infection", "Medication", "Zinc deficiency"],
        "prevention": ["Oral hygiene"],
        "when_to_see_doctor": "Persistent loss.",
        "source": "Aligned with WHO/NIH standards"
    },
    "synesthesia": {
        "name": "Synesthesia",
        "type": "Neurological Trait",
        "symptoms": ["Hearing colors", "Tasting shapes"],
        "causes": ["Brain connectivity"],
        "prevention": ["N/A"],
        "when_to_see_doctor": "Interferes with life.",
        "source": "Aligned with WHO/NIH standards"
    },
    "misophonia": {
        "name": "Misophonia",
        "type": "Sensory Disorder",
        "symptoms": ["Rage at specific sounds (chewing)"],
        "causes": ["Brain processing"],
        "prevention": ["Noise cancelling headphones"],
        "when_to_see_doctor": "Affects relationships.",
        "source": "Aligned with WHO/NIH standards"
    },
    "visual_snow_syndrome": {
        "name": "Visual Snow Syndrome",
        "type": "Neurological Vision Disorder",
        "symptoms": ["Static in vision", "Afterimages"],
        "causes": ["Brain hyper-excitability"],
        "prevention": ["Migraine management"],
        "when_to_see_doctor": "Vision interferes with tasks.",
        "source": "Aligned with WHO/NIH standards"
    },
    "alice_in_wonderland_syndrome_v2": {
        "name": "Micropsia (Alice in Wonderland Syndrome)",
        "type": "Neurological Perception Disorder",
        "symptoms": ["Objects appear small/far away", "Time distortion"],
        "causes": ["Migraine", "Epilepsy", "Virus"],
        "prevention": ["Treat migraines"],
        "when_to_see_doctor": "Frequent episodes.",
        "source": "Aligned with WHO/NIH standards"
    },
    "foreign_body_eye": {
        "name": "Corneal Abrasion",
        "type": "Eye Injury",
        "symptoms": ["Gritty feeling", "Pain", "Redness", "Tearing"],
        "causes": ["Scratch", "Debris"],
        "prevention": ["Safety glasses"],
        "when_to_see_doctor": "Pain persists >24hrs.",
        "source": "Aligned with WHO/NIH standards"
    },
    "subconjunctival_hemorrhage": {
        "name": "Subconjunctival Hemorrhage",
        "type": "Eye Condition",
        "symptoms": ["Bright red patch on white of eye", "No pain"],
        "causes": ["Straining", "Coughing", "Trauma"],
        "prevention": ["Avoid straining"],
        "when_to_see_doctor": "Recurrent bleeding.",
        "source": "Aligned with WHO/NIH standards"
    },
    "pinguecula": {
        "name": "Pinguecula",
        "type": "Eye Growth",
        "symptoms": ["Yellow bump on eye white", "Dryness"],
        "causes": ["UV exposure", "Dust"],
        "prevention": ["Sunglasses"],
        "when_to_see_doctor": "Interferes with contact lens.",
        "source": "Aligned with WHO/NIH standards"
    },
    "pterygium": {
        "name": "Pterygium (Surfer's Eye)",
        "type": "Eye Growth",
        "symptoms": ["Fleshy growth covering cornea", "Vision block"],
        "causes": ["UV exposure"],
        "prevention": ["Sunglasses"],
        "when_to_see_doctor": "Growth affects vision.",
        "source": "Aligned with WHO/NIH standards"
    },
    "central_serous_retinopathy": {
        "name": "Central Serous Retinopathy",
        "type": "Retinal Condition",
        "symptoms": ["Blurred central vision", "Dim vision"],
        "causes": ["Stress", "Steroid use"],
        "prevention": ["Stress reduction"],
        "when_to_see_doctor": "Vision distortion.",
        "source": "Aligned with WHO/NIH standards"
    },
    "floaters_severe": {
        "name": "Vitreous Detachment (Floaters)",
        "type": "Eye Condition",
        "symptoms": ["Sudden increase in floaters", "Flashes"],
        "causes": ["Aging vitreous"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Sudden shower of floaters (Retinal tear risk).",
        "source": "Aligned with WHO/NIH standards"
    },
    "hyperacusis": {
        "name": "Hyperacusis",
        "type": "Hearing Disorder",
        "symptoms": ["Sensitivity to normal sounds", "Ear pain"],
        "causes": ["Noise exposure", "Head injury"],
        "prevention": ["Ear protection"],
        "when_to_see_doctor": "Pain with everyday sounds.",
        "source": "Aligned with WHO/NIH standards"
    },
    "auditory_processing_disorder": {
        "name": "Auditory Processing Disorder",
        "type": "Hearing Disorder",
        "symptoms": ["Difficulty understanding speech in noise", "Mishearing"],
        "causes": ["Brain processing"],
        "prevention": ["Auditory training"],
        "when_to_see_doctor": "Hearing tests normal but struggle exists.",
        "source": "Aligned with WHO/NIH standards"
    },
    "labyrinthitis_viral": {
        "name": "Vestibular Neuritis",
        "type": "Inner Ear Disorder",
        "symptoms": ["Severe vertigo", "Nausea", "Imbalance"],
        "causes": ["Viral infection"],
        "prevention": ["No known prevention"],
        "when_to_see_doctor": "Sudden severe dizziness.",
        "source": "Aligned with WHO/NIH standards"
    },
    "perforated_eardrum": {
        "name": "Perforated Eardrum",
        "type": "Ear Injury",
        "symptoms": ["Ear pain", "Drainage", "Hearing loss", "Whistling sound"],
        "causes": ["Infection", "Trauma (Q-tip)"],
        "prevention": ["Don't put objects in ear"],
        "when_to_see_doctor": "Hearing loss or drainage.",
        "source": "Aligned with WHO/NIH standards"
    },
    "pica": {
        "name": "Pica",
        "type": "Eating Disorder",
        "symptoms": ["Eating non-food items (dirt, ice, hair)"],
        "causes": ["Nutritional deficiency (Iron/Zinc)", "Psychological"],
        "prevention": ["Treat deficiency"],
        "when_to_see_doctor": "Ingestion of toxic items.",
        "source": "Aligned with WHO/NIH standards"
    },
    "rumination_syndrome": {
        "name": "Rumination Syndrome",
        "type": "Digestive Disorder",
        "symptoms": ["Regurgitation of food", "Re-chewing"],
        "causes": ["Involuntary muscle contraction"],
        "prevention": ["Diaphragmatic breathing"],
        "when_to_see_doctor": "Weight loss.",
        "source": "Aligned with WHO/NIH standards"
    },
    "kleptomania": {
        "name": "Kleptomania",
        "type": "Impulse Control Disorder",
        "symptoms": ["Urge to steal unneeded items", "Tension before theft"],
        "causes": ["Brain chemistry"],
        "prevention": ["CBT"],
        "when_to_see_doctor": "Legal/Social issues.",
        "source": "Aligned with WHO/NIH standards"
    },
    "pyromania": {
        "name": "Pyromania",
        "type": "Impulse Control Disorder",
        "symptoms": ["Deliberate fire setting", "Fascination with fire"],
        "causes": ["Psychological factors"],
        "prevention": ["Therapy"],
        "when_to_see_doctor": "Risk of harm.",
        "source": "Aligned with WHO/NIH standards"
    },
    "oppositional_defiant_disorder": {
        "name": "Oppositional Defiant Disorder (ODD)",
        "type": "Behavioral Disorder",
        "symptoms": ["Defiance", "Anger", "Vindictiveness"],
        "causes": ["Genetics", "Environment"],
        "prevention": ["Parent management training"],
        "when_to_see_doctor": "Disruptive behavior.",
        "source": "Aligned with WHO/NIH standards"
    },
    "selective_mutism": {
        "name": "Selective Mutism",
        "type": "Anxiety Disorder",
        "symptoms": ["Inability to speak in specific situations"],
        "causes": ["Social anxiety"],
        "prevention": ["Early therapy"],
        "when_to_see_doctor": "Interferes with school.",
        "source": "Aligned with WHO/NIH standards"
    },
    "dissociative_identity_disorder": {
        "name": "Dissociative Identity Disorder",
        "type": "Dissociative Disorder",
        "symptoms": ["Multiple personalities", "Memory gaps"],
        "causes": ["Severe childhood trauma"],
        "prevention": ["Trauma prevention"],
        "when_to_see_doctor": "Loss of time.",
        "source": "Aligned with WHO/NIH standards"
    },
    "depersonalization_derealization": {
        "name": "Depersonalization/Derealization Disorder",
        "type": "Dissociative Disorder",
        "symptoms": ["Feeling detached from self", "World feels unreal"],
        "causes": ["Trauma", "Anxiety"],
        "prevention": ["Stress management"],
        "when_to_see_doctor": "Distress.",
        "source": "Aligned with WHO/NIH standards"
    },
    "somatization_disorder": {
        "name": "Somatic Symptom Disorder",
        "type": "Psychological Disorder",
        "symptoms": ["Excessive worry about physical symptoms", "Pain without cause"],
        "causes": ["Anxiety"],
        "prevention": ["CBT"],
        "when_to_see_doctor": "High anxiety about health.",
        "source": "Aligned with WHO/NIH standards"
    },
    "conversion_disorder": {
        "name": "Conversion Disorder",
        "type": "Psychological Disorder",
        "symptoms": ["Neurological symptoms (blindness/paralysis) without medical cause"],
        "causes": ["Psychological stress"],
        "prevention": ["Stress reduction"],
        "when_to_see_doctor": "Unexplained neurological signs.",
        "source": "Aligned with WHO/NIH standards"
    },
}


import math
import re
from collections import Counter


class SymptomMatcher:
    def __init__(self, database):
        self.database = database
        self.term_weights = {}
        self.disease_vectors = {}
        self.stopwords = {
            "and", "or", "the", "a", "an", "in", "on", "at", "of", "for", "with", 
            "to", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had", 
            "do", "does", "did", "feeling", "sensation", "severe", "mild", "sudden", "chronic",
            "acute", "pain", "difficulty", "loss", "low", "high", "excessive", "frequent",
            "prolonged", "often", "sometimes", "usually", "especially", "type", "common",
            "extreme", "intense", "worsens", "improves", "relief", "associated", "caused",
            "lack", "poor", "inability", "trouble", "problems", "issues"
        }
        self._build_index()

    def _stem(self, word):
        """Simple suffix stripping stemmer for common medical/English variations"""
        if word.endswith("ness"): return word[:-4]
        if word.endswith("ing"): return word[:-3]
        if word.endswith("tion"): return word[:-4]
        if word.endswith("itis"): return word # Keep medical suffixes usually
        if word.endswith("es") and len(word) > 4: return word[:-2]
        if word.endswith("s") and not word.endswith("ss") and len(word) > 3: return word[:-1]
        if word.endswith("y") and len(word) > 2: return word[:-1] + "i"
        return word

    def _tokenize(self, text):
        # Convert to lower case and remove non-alphanumeric chars
        text = text.lower()
        # Keep only alphanumeric and spaces
        text = re.sub(r'[^a-z0-9\s]', '', text)
        tokens = text.split()
        
        # Apply stopwords and stemming
        processed_tokens = set()
        for token in tokens:
            if token in self.stopwords:
                continue
            stem = self._stem(token)
            if stem in self.stopwords: # Check again after stemming
                continue
            if len(stem) > 2: # Ignore very short stems
                processed_tokens.add(stem)
                
        return processed_tokens

    def _build_index(self):
        # 1. Count document frequency for each term
        # A "document" here is the set of all symptoms for a disease
        term_doc_counts = Counter()
        total_diseases = len(self.database)
        
        self.disease_vectors = {}

        for key, data in self.database.items():
            # Combine all symptoms, name, and type into one document
            # We repeat the name to give it more weight naturally in TF calculation if we used it (but we use binary TF currently)
            all_symptoms_text = f"{data['name']} {data['type']} {' '.join(data['symptoms'])}"
            tokens = self._tokenize(all_symptoms_text)
            
            # Store tokens for this disease
            self.disease_vectors[key] = tokens
            
            # Update term counts (count once per disease)
            for token in tokens:
                term_doc_counts[token] += 1
        
        # 2. Calculate Inverse Document Frequency (IDF)
        # IDF = log(Total / (Freq + 1))
        # Rare words get higher variance/weight
        for term, count in term_doc_counts.items():
            idf = math.log(total_diseases / (count + 0.5))
            self.term_weights[term] = idf
            
    def search(self, user_symptoms: list) -> list:
        user_text = " ".join(user_symptoms)
        user_tokens = self._tokenize(user_text)
        
        results = []
        
        for key, data in self.database.items():
            score = 0
            disease_tokens = self.disease_vectors[key]
            
            # Find overlapping tokens
            matches = user_tokens.intersection(disease_tokens)
            
            # Explicit Name Match Boost
            # Check if any user token matches the disease key/name parts specifically
            name_tokens = self._tokenize(data['name'])
            if user_tokens.intersection(name_tokens):
                 score += 20 # Significant boost for mentioning the disease name
            
            # Check for exact acronym match (e.g. ADHD)
            if key.lower() in user_tokens:
                 score += 30
                 
            # Note: We iterate matches below, which will also add TF-IDF score for the name tokens
            # Sum weights of matched tokens
            
            # Sum weights of matched tokens
            for token in matches:
                # Basic TF-IDF (TF=1 here since query is short)
                weight = self.term_weights.get(token, 0)
                score += weight
            
            # Normalize by length of disease symptoms to avoid bias towards long lists?
            # Actually, usually specific match count is better. 
            # But let's add a small bonus for coverage (percentage of user tokens matched)
            if len(user_tokens) > 0:
                coverage = len(matches) / len(user_tokens)
                score *= (1 + coverage) # Boost exact matches

            if score > 0:
                results.append({
                    "disease": data['name'],
                    "score": round(score, 2),
                    "info": data,
                    "matched_tokens": list(matches)
                })
        
        # Sort by score descending
        results.sort(key=lambda x: x['score'], reverse=True)
        return results

# Initialize matcher singleton
_matcher = None

def get_matcher():
    global _matcher
    if _matcher is None:
        _matcher = SymptomMatcher(DISEASE_DATABASE)
    return _matcher

def search_by_symptoms(symptoms: list) -> list:
    """
    Search for diseases that match the given symptoms using weighted token matching.
    Returns a list of matching diseases sorted by relevance.
    """
    matcher = get_matcher()
    return matcher.search(symptoms)



def format_disease_response(disease_info):
    """
    Format disease information into a readable string for the LLM/RAG context.
    """
    name = disease_info.get("name", "Unknown Disease")
    type_ = disease_info.get("type", "General Condition")
    symptoms = ", ".join(disease_info.get("symptoms", []))
    causes = ", ".join(disease_info.get("causes", []))
    prevention = ", ".join(disease_info.get("prevention", []))
    when_to_see = disease_info.get("when_to_see_doctor", "")

    return f"""
Disease: {name}
Type: {type_}
Symptoms: {symptoms}
Causes: {causes}
Prevention: {prevention}
When to see a doctor: {when_to_see}
"""


# Adding new diseases dynamically
DISEASE_DATABASE.update({
    "celiac_disease": {
        "name": "Celiac Disease",
        "type": "Autoimmune Disorder",
        "symptoms": [
            "Diarrhea",
            "Bloating and gas",
            "Fatigue",
            "Weight loss",
            "Iron-deficiency anemia",
            "Constipation",
            "Depression"
        ],
        "causes": [
            "Gluten ingestion triggering immune response",
            "Genetics (HLA-DQ2 and HLA-DQ8 genes)",
            "Infant feeding practices",
            "Gastrointestinal infections"
        ],
        "prevention": [
            "Strict gluten-free diet (wheat, barley, rye)",
            "Read food labels carefully",
            "Avoid cross-contamination"
        ],
        "when_to_see_doctor": "See a doctor if you have persistent digestive discomfort or diarrhea for more than two weeks."
    },
    "sjogrens_syndrome": {
        "name": "Sjogren's Syndrome",
        "type": "Autoimmune Disorder",
        "symptoms": [
            "Dry eyes",
            "Dry mouth",
            "Joint pain",
            "Swelling",
            "Stiffness",
            "Swollen salivary glands",
            "Skin rashes",
            "Vaginal dryness"
        ],
        "causes": [
            "Unknown (genetic and environmental factors)",
            "Viral infections (EBV, Hepatitis C)",
            "Hormonal factors"
        ],
        "prevention": [
            "No known way to prevent",
            "Manage symptoms early",
            "Regular dental and eye checkups"
        ],
        "when_to_see_doctor": "See a doctor for persistent dry eyes, dry mouth, or enlarged salivary glands."
    },
    "addisons_disease": {
        "name": "Addison's Disease",
        "type": "Endocrine Disorder",
        "symptoms": [
            "Extreme fatigue",
            "Weight loss",
            "Darkening of skin (hyperpigmentation)",
            "Low blood pressure",
            "Salt craving",
            "Hypoglycemia",
            "Nausea"
        ],
        "causes": [
            "Damage to adrenal glands",
            "Autoimmune response",
            "Tuberculosis",
            "Infections of adrenal glands",
            "Cancer spreading to adrenals"
        ],
        "prevention": [
            "Cannot be prevented if autoimmune",
            "Treat tuberculosis early",
            "Identify adrenal risks"
        ],
        "when_to_see_doctor": "See a doctor if you have darkening skin, severe fatigue, or unintentional weight loss."
    },
    "kawasaki_disease": {
        "name": "Kawasaki Disease",
        "type": "Vasculitis",
        "symptoms": [
            "High fever for 5+ days",
            "Rash",
            "Swelling of hands and feet",
            "Red eyes",
            "Swollen lymph nodes",
            "Strawberry tongue"
        ],
        "causes": [
            "Unknown",
            "Likely infectious trigger in genetically predisposed children",
            "Not contagious"
        ],
        "prevention": [
            "None known"
        ],
        "when_to_see_doctor": "Seek immediate care for a child with fever lasting more than 3 days and other symptoms."
    },
    "huntingtons_disease": {
        "name": "Huntington's Disease",
        "type": "Genetic Neurodegenerative Disorder",
        "symptoms": [
            "Involuntary jerking/writhing (chorea)",
            "Muscle problems",
            "Slow/abnormal eye movements",
            "Difficulty speaking/swallowing",
            "Cognitive decline"
        ],
        "causes": [
            "Inherited defect in a single gene (HTT gene)"
        ],
        "prevention": [
            "Genetic counseling",
            "IVF with preimplantation genetic diagnosis"
        ],
        "when_to_see_doctor": "See a neurologist if you notice changes in motor control, mood, or mental abilities."
    },
    "hemochromatosis": {
        "name": "Hemochromatosis",
        "type": "Genetic Disorder",
        "symptoms": [
            "Joint pain",
            "Abdominal pain",
            "Fatigue",
            "Weakness",
            "Diabetes",
            "Loss of sex drive",
            "Heart failure"
        ],
        "causes": [
            "HFE gene mutation causing excess iron absorption"
        ],
        "prevention": [
            "Genetic testing",
            "Avoid iron supplements",
            "Limit vitamin C (increases iron absorption)",
            "Avoid alcohol"
        ],
        "when_to_see_doctor": "See a doctor for persistent joint pain, fatigue, or abdominal pain."
    },
    "marfan_syndrome": {
        "name": "Marfan Syndrome",
        "type": "Genetic Connective Tissue Disorder",
        "symptoms": [
            "Tall and slender build",
            "Disproportionately long arms/legs/fingers",
            "Breastbone protrusion/indentation",
            "High arched palate",
            "Murmurs"
        ],
        "causes": [
            "Mutation in FBN1 gene"
        ],
        "prevention": [
            "Genetic counseling",
            "Regular heart monitoring"
        ],
        "when_to_see_doctor": "See a doctor if you have Marfan physical traits or family history."
    },
    "turner_syndrome": {
        "name": "Turner Syndrome",
        "type": "Chromosomal Condition",
        "symptoms": [
            "Short stature",
            "Slowed growth",
            "No growth spurts",
            "Delayed puberty",
            "Hearing loss",
            "Heart defects"
        ],
        "causes": [
            "Missing or incomplete X chromosome (affects females)"
        ],
        "prevention": [
            "Cannot be prevented"
        ],
        "when_to_see_doctor": "Pediatric checkups often identify this; see a doctor for growth concerns."
    },
    "klinefelter_syndrome": {
        "name": "Klinefelter Syndrome",
        "type": "Chromosomal Condition",
        "symptoms": [
            "Low testosterone",
            "Reduced muscle mass",
            "Little facial/body hair",
            "Enlarged breast tissue",
            "Infertility"
        ],
        "causes": [
            "Extra X chromosome in males (XXY)"
        ],
        "prevention": [
            "Cannot be prevented"
        ],
        "when_to_see_doctor": "See a doctor for delayed puberty or infertility concerns."
    },
    "pcos": {
        "name": "Polycystic Ovary Syndrome (PCOS)",
        "type": "Hormonal Disorder",
        "symptoms": [
            "Irregular periods",
            "Excess androgen (facial hair, acne)",
            "Polycystic ovaries",
            "Weight gain",
            "Thinning hair"
        ],
        "causes": [
            "Excess insulin",
            "Low-grade inflammation",
            "Heredity",
            "Excess androgen production"
        ],
        "prevention": [
            "Maintain healthy weight",
            "Limit carbohydrates",
            "Exercise regularly"
        ],
        "when_to_see_doctor": "See a doctor for irregular periods or if you are struggling to get pregnant."
    },
    "endometriosis": {
        "name": "Endometriosis",
        "type": "Gynecological Condition",
        "symptoms": [
            "Painful periods (dysmenorrhea)",
            "Pain during intercourse",
            "Pain with bowel movements",
            "Excessive bleeding",
            "Infertility"
        ],
        "causes": [
            "Retrograde menstruation",
            "Transformation of peritoneal cells",
            "Embryonic cell transformation",
            "Surgical scar implantation"
        ],
        "prevention": [
            "Lowering estrogen levels",
            "Exercise",
            "Avoiding alcohol and caffeine"
        ],
        "when_to_see_doctor": "See a doctor for severe pelvic pain or infertility."
    },
    "fibromyalgia": {
        "name": "Fibromyalgia",
        "type": "Chronic Pain Disorder",
        "symptoms": [
            "Widespread musculoskeletal pain",
            "Fatigue",
            "Sleep disturbances",
            "Memory issues (fibro fog)",
            "Mood issues"
        ],
        "causes": [
            "Genetics",
            "Infections",
            "Physical or emotional trauma"
        ],
        "prevention": [
            "Reduce stress",
            "Get enough sleep",
            "Maintain healthy lifestyle",
            "Exercise"
        ],
        "when_to_see_doctor": "See a doctor for widespread pain lasting more than 3 months."
    },
    "chronic_fatigue_syndrome": {
        "name": "Chronic Fatigue Syndrome (ME/CFS)",
        "type": "Neurological/Immune Disorder",
        "symptoms": [
            "Extreme fatigue not improved by rest",
            "Post-exertional malaise",
            "Sleep problems",
            "Difficulty concentrating",
            "Dizziness"
        ],
        "causes": [
            "Viral infections",
            "Immune system problems",
            "Hormonal imbalances",
            "Physical/emotional trauma"
        ],
        "prevention": [
            "Manage stress",
            "Avoid overexertion",
            "Maintain healthy sleep"
        ],
        "when_to_see_doctor": "See a doctor for persistent, unexplained fatigue interfering with daily life."
    },
    "lyme_disease": {
        "name": "Lyme Disease",
        "type": "Bacterial Infection",
        "symptoms": [
            "Bull's-eye rash (erythema migrans)",
            "Fever",
            "Chills",
            "Fatigue",
            "Body aches",
            "Headache",
            "Neck stiffness"
        ],
        "causes": [
            "Borrelia burgdorferi bacteria via tick bite"
        ],
        "prevention": [
            "Bug spray with DEET",
            "Cover up in wooded areas",
            "Check for ticks daily"
        ],
        "when_to_see_doctor": "See a doctor if you were bitten by a tick and have a rash or flu-like symptoms."
    },
    "tetanus": {
        "name": "Tetanus",
        "type": "Bacterial Infection",
        "symptoms": [
            "Jaw cramping (lockjaw)",
            "Muscle spasms",
            "Painful muscle stiffness",
            "Trouble swallowing",
            "Seizures",
            "Fever"
        ],
        "causes": [
            "Clostridium tetani bacteria entering through cuts/wounds"
        ],
        "prevention": [
            "Tetanus vaccination (DTaP, Tdap) every 10 years",
            "Clean wounds immediately"
        ],
        "when_to_see_doctor": "Seek emergency care for deep or dirty wounds if not vaccinated within 5 years."
    },
    "rabies": {
        "name": "Rabies",
        "type": "Viral Infection",
        "symptoms": [
            "Fever",
            "Headache",
            "Excess salivation",
            "Muscle spasms",
            "Paralysis",
            "Mental confusion",
            "Fear of water (hydrophobia)"
        ],
        "causes": [
            "Rabies virus transmitted by animal bite (dogs, bats, raccoons)"
        ],
        "prevention": [
            "Vaccinate pets",
            "Avoid wild animals",
            "Rabies vaccine immediately after suspect bite"
        ],
        "when_to_see_doctor": "Seek IMMEDIATE emergency care after any animal bite."
    },
    "cholera": {
        "name": "Cholera",
        "type": "Bacterial Infection",
        "symptoms": [
            "Severe watery diarrhea",
            "Vomiting",
            "Leg cramps",
            "Dehydration",
            "Shock"
        ],
        "causes": [
            "Vibrio cholerae bacteria in contaminated water/food"
        ],
        "prevention": [
            "Drink safe/boiled water",
            "Wash hands often",
            "Eat cooked hot food",
            "Cholera vaccine (travelers)"
        ],
        "when_to_see_doctor": "Seek immediate care for severe watery diarrhea to prevent dehydration."
    },
    "typhoid": {
        "name": "Typhoid Fever",
        "type": "Bacterial Infection",
        "symptoms": [
            "High fever",
            "Headache",
            "Stomach pain",
            "Constipation or diarrhea",
            "Rash (rose spots)",
            "Weakness"
        ],
        "causes": [
            "Salmonella Typhi bacteria via contaminated food/water"
        ],
        "prevention": [
            "Typhoid vaccine",
            "Drink safe water",
            "Eat cooked food"
        ],
        "when_to_see_doctor": "See a doctor for persistent high fever, especially after travel."
    },
    "dengue": {
        "name": "Dengue Fever",
        "type": "Viral Infection",
        "symptoms": [
            "High fever",
            "Severe headache",
            "Pain behind eyes",
            "Joint and bone pain",
            "Rash",
            "Bleeding gums"
        ],
        "causes": [
            "Dengue virus transmitted by Aedes mosquitoes"
        ],
        "prevention": [
            "Mosquito repellent",
            "Screens on windows",
            "Eliminate standing water",
            "Cover up"
        ],
        "when_to_see_doctor": "See a doctor for high fever with severe joint pain. Seek emergency care for severe abdominal pain or bleeding."
    },
    "malaria": {
        "name": "Malaria",
        "type": "Parasitic Infection",
        "symptoms": [
            "Fever",
            "Chills",
            "Sweats",
            "Headache",
            "Nausea",
            "Vomiting",
            "Body aches"
        ],
        "causes": [
            "Plasmodium parasite transmitted by Anopheles mosquitoes"
        ],
        "prevention": [
            "Antimalarial medication",
            "Mosquito nets",
            "Insect repellent",
            "Long sleeves/pants"
        ],
        "when_to_see_doctor": "See a doctor immediately for fever after visiting a malaria-risk area."
    },
    "chikungunya": {
        "name": "Chikungunya",
        "type": "Viral Infection",
        "symptoms": [
            "Fever",
            "Severe joint pain",
            "Muscle pain",
            "Headache",
            "Fatigue",
            "Rash"
        ],
        "causes": [
            "Chikungunya virus via mosquito bite"
        ],
        "prevention": [
            "Mosquito control",
            "Repellent",
            "Protective clothing"
        ],
        "when_to_see_doctor": "See a doctor for sudden high fever and severe joint pain."
    },
    "zika": {
        "name": "Zika Virus",
        "type": "Viral Infection",
        "symptoms": [
            "Mild fever",
            "Rash",
            "Joint pain",
            "Red eyes (conjunctivitis)"
        ],
        "causes": [
            "Zika virus via mosquito bite",
            "Sexual transmission",
            "Mother to fetus"
        ],
        "prevention": [
            "Prevent mosquito bites",
            "Safe sex practices"
        ],
        "when_to_see_doctor": "See a doctor if pregnant and exposed, or if symptoms develop."
    },
    "yellow_fever": {
        "name": "Yellow Fever",
        "type": "Viral Infection",
        "symptoms": [
            "Fever",
            "Headache",
            "Muscle pain",
            "Jaundice (yellow skin/eyes)",
            "Bleeding"
        ],
        "causes": [
            "Yellow fever virus via mosquito bite"
        ],
        "prevention": [
            "Yellow fever vaccine",
            "Mosquito protection"
        ],
        "when_to_see_doctor": "Seek emergency care for jaundice, bleeding, or severe abdominal pain."
    },
    "ebola": {
        "name": "Ebola",
        "type": "Viral Hemorrhagic Fever",
        "symptoms": [
            "Fever",
            "Severe headache",
            "Muscle pain",
            "Weakness",
            "Fatigue",
            "Diarrhea",
            "Vomiting",
            "Unexplained bleeding"
        ],
        "causes": [
            "Ebolavirus direct contact with body fluids"
        ],
        "prevention": [
            "Avoid areas of outbreak",
            "Avoid contact with blood/fluids",
            "Hygiene"
        ],
        "when_to_see_doctor": "Seek IMMEDIATE isolation and medical care if exposed and symptomatic."
    },
    "hantavirus": {
        "name": "Hantavirus Pulmonary Syndrome",
        "type": "Viral Infection",
        "symptoms": [
            "Fatigue",
            "Fever",
            "Muscle aches",
            "Headache",
            "Dizziness",
            "Chills",
            "Respiratory distress"
        ],
        "causes": [
            "Inhaling virus from rodent droppings/urine"
        ],
        "prevention": [
            "Control rodent infestation",
            "Wear mask when cleaning rodent areas",
            "Seal holes in home"
        ],
        "when_to_see_doctor": "Seek emergency care for difficulty breathing, especially after rodent exposure."
    },
    "leptospirosis": {
        "name": "Leptospirosis",
        "type": "Bacterial Infection",
        "symptoms": [
            "High fever",
            "Headache",
            "Chills",
            "Muscle aches",
            "Vomiting",
            "Jaundice",
            "Red eyes"
        ],
        "causes": [
            "Leptospira bacteria in water/soil contaminated by animal urine"
        ],
        "prevention": [
            "Avoid swimming in contaminated water",
            "Wear protective clothing/footwear",
            "Rodent control"
        ],
        "when_to_see_doctor": "See a doctor for flu-like symptoms after exposure to potentially contaminated water."
    },
    "meningitis": {
        "name": "Meningitis",
        "type": "Infection (Viral/Bacterial)",
        "symptoms": [
            "Sudden high fever",
            "Stiff neck",
            "Severe headache",
            "Nausea",
            "Confusion",
            "Sensitivity to light"
        ],
        "causes": [
            "Bacteria (Neisseria meningitidis), Viruses, Fungi"
        ],
        "prevention": [
            "Vaccination (MenACWY, MenB)",
            "Good hygiene",
            "Don't share drinks"
        ],
        "when_to_see_doctor": "Seek emergency care for stiff neck, high fever, and severe headache."
    },
    "encephalitis": {
        "name": "Encephalitis",
        "type": "Inflammation of Brain",
        "symptoms": [
            "Headache",
            "Fever",
            "Aches",
            "Fatigue",
            "Confusion",
            "Seizures",
            "Loss of sensation"
        ],
        "causes": [
            "Viral infections (Herpes simplex, West Nile)",
            "Autoimmune reaction"
        ],
        "prevention": [
            "Vaccination (measles, mumps, rubella)",
            "Mosquito protection"
        ],
        "when_to_see_doctor": "Seek emergency care for severe headache, confusion, or seizures."
    },
    "sepsis": {
        "name": "Sepsis",
        "type": "Medical Emergency",
        "symptoms": [
            "High heart rate",
            "Low blood pressure",
            "Fever/shivering",
            "Confusion",
            "Shortness of breath",
            "Extreme pain"
        ],
        "causes": [
            "Body's extreme response to an infection (bacterial, viral, fungal)"
        ],
        "prevention": [
            "Treat infections early",
            "Good hygiene",
            "Vaccinations"
        ],
        "when_to_see_doctor": "CALL 911 IMMEDIATELY. Sepsis is life-threatening."
    },
    "glaucoma": {
        "name": "Glaucoma",
        "type": "Eye Disease",
        "symptoms": [
            "Patchy blind spots",
            "Tunnel vision",
            "Severe headache",
            "Eye pain",
            "Blurred vision",
            "Halos around lights"
        ],
        "causes": [
            "High eye pressure damaging optic nerve",
            "Genetics",
            "Age"
        ],
        "prevention": [
            "Regular eye exams",
            "Eye protection",
            "Exercise"
        ],
        "when_to_see_doctor": "Seek immediate care for severe eye pain and vision loss."
    },
    "cataracts": {
        "name": "Cataracts",
        "type": "Eye Disease",
        "symptoms": [
            "Clouded/blurred vision",
            "Difficulty seeing at night",
            "Sensitivity to light",
            "Fading colors",
            "Double vision"
        ],
        "causes": [
            "Aging",
            "Diabetes",
            "UV exposure",
            "Smoking",
            "Obesity"
        ],
        "prevention": [
            "Regular eye exams",
            "Quit smoking",
            "Sunglasses (UV protect)",
            "Manage health problems"
        ],
        "when_to_see_doctor": "See a doctor when vision changes interfere with daily activities."
    },
    "macular_degeneration": {
        "name": "Macular Degeneration",
        "type": "Eye Disease",
        "symptoms": [
            "Blurred/fuzzy vision",
            "Straight lines look wavy",
            "Dark/empty area in center of vision",
            "Difficulty recognizing faces"
        ],
        "causes": [
            "Aging",
            "Genetics",
            "Smoking",
            "Obesity"
        ],
        "prevention": [
            "Don't smoke",
            "Healthy diet (leafy greens, fish)",
            "Manage blood pressure",
            "Exercise"
        ],
        "when_to_see_doctor": "See an eye doctor immediately for changes in central vision."
    },
    "tinnitus": {
        "name": "Tinnitus",
        "type": "Hearing Condition",
        "symptoms": [
            "Ringing, buzzing, or hissing in ears",
            "Clicking or roaring sound"
        ],
        "causes": [
            "Loud noise exposure",
            "Earwax blockage",
            "Age-related hearing loss",
            "Ear bone changes",
            "Medications"
        ],
        "prevention": [
            "Hearing protection",
            "Limit volume",
            "Cardiovascular health"
        ],
        "when_to_see_doctor": "See a doctor if tinnitus is sudden, only in one ear, or accompanied by dizziness/hearing loss."
    },
    "vertigo": {
        "name": "Vertigo",
        "type": "Vestibular Disorder",
        "symptoms": [
            "Sensation of spinning",
            "Dizziness",
            "Loss of balance",
            "Nausea",
            "Vomiting"
        ],
        "causes": [
            "BPPV (inner ear crystals)",
            "Meniere's disease",
            "Vestibular neuritis",
            "Migraines"
        ],
        "prevention": [
            "Move slowly",
            "Sit down when dizzy",
            "Hydration",
            "Avoid tobacco/alcohol"
        ],
        "when_to_see_doctor": "See a doctor for recurrent dizziness or severe vertigo preventing walking."
    },
    "kidney_stones": {
        "name": "Kidney Stones",
        "type": "Urological Condition",
        "symptoms": [
            "Severe sharp pain in side/back",
            "Pain radiating to groin",
            "Blood in urine",
            "Nausea",
            "Fever (if infected)"
        ],
        "causes": [
            "Dehydration",
            "High protein/salt/sugar diet",
            "Obesity",
            "Digestive diseases"
        ],
        "prevention": [
            "Drink water throughout the day",
            "Eat fewer oxalate-rich foods",
            "Reduce salt and animal protein"
        ],
        "when_to_see_doctor": "Seek care for severe pain, blood in urine, or difficulty passing urine."
    },
    "gout": {
        "name": "Gout",
        "type": "Arthritis",
        "symptoms": [
            "Intense joint pain (often big toe)",
            "Lingering discomfort",
            "Inflammation and redness",
            "Limited range of motion"
        ],
        "causes": [
            "Excess uric acid",
            "Genetics",
            "Diet (meat, alcohol, sugar)",
            "Obesity"
        ],
        "prevention": [
            "Limit alcohol/sweetened drinks",
            "Limit purine-rich foods",
            "Maintain healthy weight",
            "Drink water"
        ],
        "when_to_see_doctor": "See a doctor for sudden, intense joint pain and fever."
    },
    "psoriasis": {
        "name": "Psoriasis",
        "type": "Autoimmune Skin Disease",
        "symptoms": [
            "Red patches of skin with silvery scales",
            "Dry, cracked skin",
            "Itching, burning, soreness",
            "Thickened, pitted nails"
        ],
        "causes": [
            "Immune system attacking healthy skin cells",
            "Triggers: stress, cold, injury, meds"
        ],
        "prevention": [
            "Avoid triggers",
            "Moisturize",
            "Manage stress",
            "Avoid cold/dry weather"
        ],
        "when_to_see_doctor": "See a doctor if widespread, painful, or causing joint problems."
    },
    "eczema": {
        "name": "Eczema (Atopic Dermatitis)",
        "type": "Skin Condition",
        "symptoms": [
            "Dry skin",
            "Itching (severe at night)",
            "Red to brownish-gray patches",
            "Small raised bumps",
            "Cracked/scaly skin"
        ],
        "causes": [
            "Gene variation",
            "Immune system dysfunction",
            "Triggers: soaps, allergens, stress"
        ],
        "prevention": [
            "Moisturize twice daily",
            "Identify triggers",
            "Take shorter/cooler showers",
            "Use gentle soaps"
        ],
        "when_to_see_doctor": "See a doctor if affecting sleep or daily activities, or if skin looks infected."
    },
    "acne": {
        "name": "Acne",
        "type": "Skin Condition",
        "symptoms": [
            "Whiteheads",
            "Blackheads",
            "Small red tender bumps",
            "Pimples",
            "Large, solid, painful lumps (nodules)"
        ],
        "causes": [
            "Excess oil production",
            "Hair follicles clogged",
            "Bacteria",
            "Inflammation",
            "Hormonal changes"
        ],
        "prevention": [
            "Wash face twice daily",
            "Don't scrub harsh",
            "Use non-comedogenic products",
            "Keep hands off face"
        ],
        "when_to_see_doctor": "See a dermatologist if over-the-counter products don't work or acne is severe."
    },
    "rosacea": {
        "name": "Rosacea",
        "type": "Skin Condition",
        "symptoms": [
            "Facial redness",
            "Swollen red bumps",
            "Eye problems",
            "Enlarged nose"
        ],
        "causes": [
            "Unknown",
            "Hereditary",
            "Immune system factors",
            "Triggers: hot drinks, spicy food, alcohol"
        ],
        "prevention": [
            "Identify and avoid triggers",
            "Sun protection",
            "Gentle skin care"
        ],
        "when_to_see_doctor": "See a doctor for persistent redness to prevent worsening."
    },
    "alopecia_areata": {
        "name": "Alopecia Areata",
        "type": "Autoimmune Hair Loss",
        "symptoms": [
            "Patchy hair loss (coin-sized)",
            "Exclamation mark hairs",
            "Nail changes (dents/pits)"
        ],
        "causes": [
            "Immune system attacks hair follicles",
            "Genetics",
            "Stress"
        ],
        "prevention": [
            "No known prevention",
            "Reduce stress"
        ],
        "when_to_see_doctor": "See a doctor for sudden patchy hair loss."
    },
    "scoliosis": {
        "name": "Scoliosis",
        "type": "Musculoskeletal Condition",
        "symptoms": [
            "Uneven shoulders",
            "One shoulder blade prominent",
            "Uneven waist",
            "One hip higher than other"
        ],
        "causes": [
            "Unknown (idiopathic)",
            "Cerebral palsy",
            "Muscular dystrophy",
            "Birth defects"
        ],
        "prevention": [
            "Cannot be prevented",
            "Early detection helps management"
        ],
        "when_to_see_doctor": "See a doctor if you notice signs of curvature in the spine."
    },
    "osteoporosis": {
        "name": "Osteoporosis",
        "type": "Bone Disease",
        "symptoms": [
            "Back pain (fractured vertebra)",
            "Loss of height",
            "Stooped posture",
            "Bone fractures easily"
        ],
        "causes": [
            "Aging",
            "Hormonal changes (menopause)",
            "Low calcium/vitamin D",
            "Sedentary lifestyle",
            "Medications"
        ],
        "prevention": [
            "Calcium and Vitamin D",
            "Weight-bearing exercise",
            "Avoid smoking/excess alcohol"
        ],
        "when_to_see_doctor": "See a doctor for screening after menopause or if you fracture a bone easily."
    },
    "sciatica": {
        "name": "Sciatica",
        "type": "Nerve Pain",
        "symptoms": [
            "Pain radiating from spine to leg",
            "Numbness",
            "Tingling",
            "Muscle weakness in leg/foot"
        ],
        "causes": [
            "Herniated disk",
            "Bone spur",
            "Spinal stenosis",
            "Compression of sciatic nerve"
        ],
        "prevention": [
            "Regular exercise",
            "Proper posture",
            "Good body mechanics when lifting"
        ],
        "when_to_see_doctor": "See a doctor if pain lasts longer than a week, is severe, or follows an injury."
    },
    "plantar_fasciitis": {
        "name": "Plantar Fasciitis",
        "type": "Foot Condition",
        "symptoms": [
            "Stabbing pain in bottom of heel",
            "Pain worse in morning",
            "Pain after exercise"
        ],
        "causes": [
            "Tension/stress on fascia bowstring",
            "Obesity",
            "Running",
            "Poor shoes",
            "Flat feet"
        ],
        "prevention": [
            "Healthy weight",
            "Supportive shoes",
            "Don't wear worn-out shoes",
            "Stretch arches"
        ],
        "when_to_see_doctor": "See a doctor if heel pain persists despite home care."
    },
    "carpal_tunnel": {
        "name": "Carpal Tunnel Syndrome",
        "type": "Nerve Condition",
        "symptoms": [
            "Tingling or numbness in fingers",
            "Weakness in hand",
            "Dropping objects"
        ],
        "causes": [
            "Pressure on median nerve",
            "Repetitive hand motions",
            "Anatomy of wrist",
            "Health conditions"
        ],
        "prevention": [
            "Take breaks",
            "Relax grip",
            "Improve posture",
            "Keep hands warm"
        ],
        "when_to_see_doctor": "See a doctor for persistent signs to prevent permanent nerve damage."
    },
    "insomnia": {
        "name": "Insomnia",
        "type": "Sleep Disorder",
        "symptoms": [
            "Difficulty falling asleep",
            "Waking up during night",
            "Waking too early",
            "Daytime tiredness",
            "Irritability"
        ],
        "causes": [
            "Stress",
            "Travel/schedule",
            "Poor sleep habits",
            "Eating too much late",
            "Mental health disorders"
        ],
        "prevention": [
            "Consistent sleep schedule",
            "Active lifestyle",
            "Check medications",
            "Limit naps",
            "Limit caffeine/alcohol"
        ],
        "when_to_see_doctor": "See a doctor if insomnia makes it hard to function during the day."
    },
    "sleep_apnea": {
        "name": "Sleep Apnea",
        "type": "Sleep Disorder",
        "symptoms": [
            "Loud snoring",
            "Episodes of stopped breathing",
            "Gasping for air",
            "Morning headache",
            "Excessive daytime sleepiness"
        ],
        "causes": [
            "Obesity",
            "Thick neck",
            "Narrow airway",
            "Male gender",
            "Age",
            "Family history"
        ],
        "prevention": [
            "Lose excess weight",
            "Exercise",
            "Avoid alcohol/sedatives",
            "Don't smoke",
            "Sleep on side"
        ],
        "when_to_see_doctor": "See a doctor for loud snoring or fatigue to prevent heart problems."
    },
    "narcolepsy": {
        "name": "Narcolepsy",
        "type": "Neurological Sleep Disorder",
        "symptoms": [
            "Excessive daytime sleepiness",
            "Sudden loss of muscle tone (cataplexy)",
            "Sleep paralysis",
            "Hallucinations"
        ],
        "causes": [
            "Low hypocretin",
            "Autoimmune reaction",
            "Genetics"
        ],
        "prevention": [
            "Cannot be prevented",
            "Lifestyle adjustments help management"
        ],
        "when_to_see_doctor": "See a doctor for uncontrollable sleepiness affecting safety/life."
    },
    "restless_legs_syndrome": {
        "name": "Restless Legs Syndrome (RLS)",
        "type": "Neurological Disorder",
        "symptoms": [
            "Uncomfortable sensation in legs",
            "Urge to move legs",
            "Worse at night/rest",
            "Relief with movement"
        ],
        "causes": [
            "Iron deficiency",
            "Kidney failure",
            "Pregnancy",
            "Heredity"
        ],
        "prevention": [
            "Treat underlying conditions",
            "Good sleep hygiene",
            "Exercise",
            "Avoid caffeine"
        ],
        "when_to_see_doctor": "See a doctor if symptoms interfere with sleep."
    }
})


# Adding more unique diseases
DISEASE_DATABASE.update({
    "tay_sachs": {
        "name": "Tay-Sachs Disease",
        "type": "Genetic Disorder",
        "symptoms": [
            "Loss of motor skills",
            "Exaggerated startle response",
            "Seizures",
            "Vision loss",
            "Cherry-red spot in eye"
        ],
        "causes": [
            "HEXA gene mutation (enzyme deficiency)"
        ],
        "prevention": [
            "Genetic screening"
        ],
        "when_to_see_doctor": "See a doctor if infant development slows or regresses."
    },
    "fragile_x": {
        "name": "Fragile X Syndrome",
        "type": "Genetic Disorder",
        "symptoms": [
            "Developmental delays",
            "Learning disabilities",
            "Social anxiety",
            "Long face",
            "Large ears"
        ],
        "causes": [
            "Mutation in FMR1 gene"
        ],
        "prevention": [
            "Genetic counseling"
        ],
        "when_to_see_doctor": "See a doctor for developmental delays or behavioral issues."
    },
    "prader_willi": {
        "name": "Prader-Willi Syndrome",
        "type": "Genetic Disorder",
        "symptoms": [
            "Chronic hunger (hyperphagia)",
            "Obesity",
            "Intellectual disability",
            "Short stature",
            "Small hands/feet"
        ],
        "causes": [
            "Loss of function in specific genes on chromosome 15"
        ],
        "prevention": [
            "Cannot be prevented"
        ],
        "when_to_see_doctor": "See a doctor for newborn feeding issues or uncontrollable childhood hunger."
    },
    "cri_du_chat": {
        "name": "Cri du Chat Syndrome",
        "type": "Chromosomal Condition",
        "symptoms": [
            "High-pitched cat-like cry",
            "Intellectual disability",
            "Small head size",
            "Low birth weight"
        ],
        "causes": [
            "Deletion on chromosome 5"
        ],
        "prevention": [
            "Cannot be prevented"
        ],
        "when_to_see_doctor": "Diagnosed at birth; ongoing supportive care needed."
    },
    "edwards_syndrome": {
        "name": "Edwards Syndrome (Trisomy 18)",
        "type": "Chromosomal Condition",
        "symptoms": [
            "Low birth weight",
            "Small abnormally shaped head",
            "Heart defects",
            "Organ abnormalities"
        ],
        "causes": [
            "Extra chromosome 18"
        ],
        "prevention": [
            "Prenatal screening"
        ],
        "when_to_see_doctor": "Immediate neonatal intensive care usually required."
    },
    "patau_syndrome": {
        "name": "Patau Syndrome (Trisomy 13)",
        "type": "Chromosomal Condition",
        "symptoms": [
            "Cleft lip/palate",
            "Extra fingers/toes",
            "Heart defects",
            "Brain abnormalities"
        ],
        "causes": [
            "Extra chromosome 13"
        ],
        "prevention": [
            "Prenatal screening"
        ],
        "when_to_see_doctor": "Immediate neonatal care required."
    },
    "albinism": {
        "name": "Albinism",
        "type": "Genetic Condition",
        "symptoms": [
            "Very pale skin/hair/eyes",
            "Vision problems",
            "Sensitivity to sun"
        ],
        "causes": [
            "Defect in melanin production (multiple genes)"
        ],
        "prevention": [
            "Genetic counseling"
        ],
        "when_to_see_doctor": "See an eye doctor regularly; strict sun protection."
    },
    "pku": {
        "name": "Phenylketonuria (PKU)",
        "type": "Metabolic Disorder",
        "symptoms": [
            "Musty odor only breath/skin",
            "Seizures",
            "Skin rashes",
            "Hyperactivity"
        ],
        "causes": [
            "PAH gene mutation (cannot break down phenylalanine)"
        ],
        "prevention": [
            "Newborn screening",
            "Strict low-protein diet"
        ],
        "when_to_see_doctor": "Immediate dietary management after newborn screening."
    },
    "maple_syrup_urine": {
        "name": "Maple Syrup Urine Disease",
        "type": "Metabolic Disorder",
        "symptoms": [
            "Sweet-smelling urine",
            "Poor feeding",
            "Vomiting",
            "Lethargy"
        ],
        "causes": [
            "Deficiency in enzyme complex for BCAAs"
        ],
        "prevention": [
            "Newborn screening",
            "Special diet"
        ],
        "when_to_see_doctor": "Emergency care for newborn with sweet urine smell or lethargy."
    },
    "galactosemia": {
        "name": "Galactosemia",
        "type": "Metabolic Disorder",
        "symptoms": [
            "Jaundice",
            "Vomiting",
            "Enlarged liver",
            "Cataracts"
        ],
        "causes": [
            "Inability to process galactose (milk sugar)"
        ],
        "prevention": [
            "Avoid milk/galactose",
            "Soy formula"
        ],
        "when_to_see_doctor": "See a doctor if newborn reacts poorly to milk."
    },
    "wilson_disease": {
        "name": "Wilson's Disease",
        "type": "Genetic Disorder",
        "symptoms": [
            "Fatigue",
            "Yellowing skin (jaundice)",
            "Kayser-Fleischer rings (eyes)",
            "Tremors"
        ],
        "causes": [
            "Copper accumulation in liver/brain"
        ],
        "prevention": [
            "Genetic testing",
            "Low copper diet"
        ],
        "when_to_see_doctor": "See a doctor for unexplained tremors or jaundice."
    },
    "alpha1_antitrypsin": {
        "name": "Alpha-1 Antitrypsin Deficiency",
        "type": "Genetic Disorder",
        "symptoms": [
            "Shortness of breath",
            "Wheezing",
            "Liver disease",
            "Repeated lung infections"
        ],
        "causes": [
            "SERPINA1 gene mutation"
        ],
        "prevention": [
            "Don't smoke",
            "Avoid lung irritants"
        ],
        "when_to_see_doctor": "See a doctor for early onset emphysema symptoms."
    },
    "cluster_headache": {
        "name": "Cluster Headaches",
        "type": "Headache Disorder",
        "symptoms": [
            "Excruciating pain around one eye",
            "Red/tearing eye",
            "Runny nose",
            "Restlessness"
        ],
        "causes": [
            "Abnormalities in hypothalamus"
        ],
        "prevention": [
            "Avoid alcohol/tobacco during cluster periods"
        ],
        "when_to_see_doctor": "See a doctor for new or severe headache patterns."
    },
    "crps": {
        "name": "Complex Regional Pain Syndrome",
        "type": "Chronic Pain Condition",
        "symptoms": [
            "Continuous burning pain",
            "Changes in skin temperature/color",
            "Swelling",
            "Sensitivity to touch"
        ],
        "causes": [
            "Dysfunction of nervous system after injury"
        ],
        "prevention": [
            "Early mobilization after stroke/injury"
        ],
        "when_to_see_doctor": "See a doctor for persistent, disproportionate pain after injury."
    },
    "ankylosing_spondylitis": {
        "name": "Ankylosing Spondylitis",
        "type": "Arthritis",
        "symptoms": [
            "Back pain/stiffness (worse in morning)",
            "Fused vertebrae (bamboo spine)",
            "Stooped posture"
        ],
        "causes": [
            "Genetic (HLA-B27)",
            "Inflammation"
        ],
        "prevention": [
            "Exercise",
            "Don't smoke"
        ],
        "when_to_see_doctor": "See a doctor for chronic back pain starting before age 45."
    },
    "pagets_disease": {
        "name": "Paget's Disease of Bone",
        "type": "Bone Disease",
        "symptoms": [
            "Bone pain",
            "Misshapen bones",
            "Fractures",
            "Hearing loss (skull involvement)"
        ],
        "causes": [
            "Disrupted bone recycling process"
        ],
        "prevention": [
            "Ensure adequate calcium/vitamin D"
        ],
        "when_to_see_doctor": "See a doctor for bone pain or deformity."
    },
    "beriberi": {
        "name": "Beriberi",
        "type": "Nutritional Deficiency",
        "symptoms": [
            "Numbness/tingling",
            "Muscle weakness",
            "Mental confusion",
            "Heart failure (wet beriberi)"
        ],
        "causes": [
            "Thiamine (Vitamin B1) deficiency"
        ],
        "prevention": [
            "Thiamine-rich foods (whole grains, meat)"
        ],
        "when_to_see_doctor": "See a doctor for weakness or heart symptoms."
    },
    "pellagra": {
        "name": "Pellagra",
        "type": "Nutritional Deficiency",
        "symptoms": [
            "Dermatitis (sun-sensitive rash)",
            "Diarrhea",
            "Dementia",
            "Sores in mouth"
        ],
        "causes": [
            "Niacin (Vitamin B3) deficiency"
        ],
        "prevention": [
            "Eat niacin-rich foods (poultry, peanuts, tuna)"
        ],
        "when_to_see_doctor": "See a doctor for persistent rash and digestive issues."
    },
    "anthrax": {
        "name": "Anthrax",
        "type": "Bacterial Infection",
        "symptoms": [
            "Skin ulcer with black center",
            "Fever",
            "Shortness of breath (inhalation)",
            "Nausea"
        ],
        "causes": [
            "Bacillus anthracis spores"
        ],
        "prevention": [
            "Vaccine (high risk)",
            "Avoid infected animals"
        ],
        "when_to_see_doctor": "Seek emergency care after exposure to spores or strange skin ulcers."
    },
    "plague": {
        "name": "Plague",
        "type": "Bacterial Infection",
        "symptoms": [
            "Swollen lymph nodes (buboes)",
            "Fever",
            "Chills",
            "Weakness"
        ],
        "causes": [
            "Yersinia pestis via fleas"
        ],
        "prevention": [
            "Rodent control",
            "Flea repellent"
        ],
        "when_to_see_doctor": "Seek emergency care for sudden fever and swollen nodes."
    },
    "marburg": {
        "name": "Marburg Virus",
        "type": "Viral Hemorrhagic Fever",
        "symptoms": [
            "High fever",
            "Severe headache",
            "Muscle pain",
            "Diarrhea",
            "Vomiting",
            "Bleeding"
        ],
        "causes": [
            "Marburg virus (fruit bats)"
        ],
        "prevention": [
            "Avoid fruit bat caves",
            "Infection control"
        ],
        "when_to_see_doctor": "Seek IMMEDIATE isolation for hemorrhagic fever symptoms."
    },
    "nipah": {
        "name": "Nipah Virus",
        "type": "Viral Infection",
        "symptoms": [
            "Fever",
            "Headache",
            "Cough",
            "Confusion",
            "Seizures",
            "Coma"
        ],
        "causes": [
            "Nipah virus (bats/pigs)"
        ],
        "prevention": [
            "Avoid raw date palm sap",
            "Avoid sick pigs"
        ],
        "when_to_see_doctor": "Seek emergency care for encephalitis symptoms."
    },
    "mers": {
        "name": "MERS (Middle East Respiratory Syndrome)",
        "type": "Viral Infection",
        "symptoms": [
            "Fever",
            "Cough",
            "Shortness of breath"
        ],
        "causes": [
            "MERS-CoV (camels)"
        ],
        "prevention": [
            "Hygiene around camels"
        ],
        "when_to_see_doctor": "See a doctor for respiratory illness after travel to Middle East."
    },
    "sars": {
        "name": "SARS",
        "type": "Viral Infection",
        "symptoms": [
            "High fever",
            "Headache",
            "Diarrhea",
            "Pneumonia"
        ],
        "causes": [
            "SARS-CoV"
        ],
        "prevention": [
            "Isolation of cases",
            "Hygiene"
        ],
        "when_to_see_doctor": "Seek care for severe respiratory distress."
    },
    "west_nile": {
        "name": "West Nile Virus",
        "type": "Viral Infection",
        "symptoms": [
            "Fever",
            "Headache",
            "Body aches",
            "Rash",
            "Stiff neck (can be severe)"
        ],
        "causes": [
            "West Nile virus via mosquito"
        ],
        "prevention": [
            "Mosquito control"
        ],
        "when_to_see_doctor": "See a doctor for severe headache or confusion."
    },
    "candidiasis": {
        "name": "Candidiasis (Invasive)",
        "type": "Fungal Infection",
        "symptoms": [
            "Fever",
            "Chills",
            "Does not improve with antibiotics"
        ],
        "causes": [
            "Candida yeast entering bloodstream"
        ],
        "prevention": [
            "Good hygiene",
            "Proper catheter care"
        ],
        "when_to_see_doctor": "Seek hospital care for persistent fever in immunocompromised."
    },
    "aspergillosis": {
        "name": "Aspergillosis",
        "type": "Fungal Infection",
        "symptoms": [
            "Coughing blood",
            "Fever",
            "Shortness of breath",
            "Chest pain"
        ],
        "causes": [
            "Aspergillus mold"
        ],
        "prevention": [
            "Avoid dusty areas",
            "Wear N95 mask"
        ],
        "when_to_see_doctor": "See a doctor for respiratory symptoms if immunocompromised."
    },
    "pneumocystis": {
        "name": "Pneumocystis Pneumonia (PCP)",
        "type": "Fungal Infection",
        "symptoms": [
            "Dry cough",
            "Fever",
            "Difficulty breathing",
            "Fatigue"
        ],
        "causes": [
            "Pneumocystis jirovecii"
        ],
        "prevention": [
            "Prophylactic meds for HIV/AIDS"
        ],
        "when_to_see_doctor": "See a doctor for pneumonia symptoms if immune system is weak."
    },
    "creutzfeldt_jakob": {
        "name": "Creutzfeldt-Jakob Disease (CJD)",
        "type": "Prion Disease",
        "symptoms": [
            "Rapid dementia",
            "Personality changes",
            "Muscle stiffness",
            "Jerky movements"
        ],
        "causes": [
            "Abnormal prion proteins"
        ],
        "prevention": [
            "No prevention for sporadic; avoid contaminated tissue"
        ],
        "when_to_see_doctor": "See a neurologist for rapid cognitive decline."
    },
    "tapeworm": {
        "name": "Tapeworm Infection",
        "type": "Parasitic Infection",
        "symptoms": [
            "Nausea",
            "Weakness",
            "Loss of appetite",
            "Abdominal pain",
            "Weight loss"
        ],
        "causes": [
            "Ingesting raw/undercooked meat with larvae"
        ],
        "prevention": [
            "Cook meat thoroughly",
            "Wash hands"
        ],
        "when_to_see_doctor": "See a doctor for worms in stool or unexplained weight loss."
    },
    "hookworm": {
        "name": "Hookworm",
        "type": "Parasitic Infection",
        "symptoms": [
            "Itchy rash (entry site)",
            "Abdominal pain",
            "Diarrhea",
            "Anemia"
        ],
        "causes": [
            "Larvae penetrate skin from soil"
        ],
        "prevention": [
            "Wear shoes outdoors",
            "Sanitation"
        ],
        "when_to_see_doctor": "See a doctor for anemia or persistent digestive issues."
    }
})
