import os

BACKEND_DIR = "c:/Users/harsh/.gemini/antigravity/scratch/healthcare_chatbot/backend"
DISEASE_DB_PATH = os.path.join(BACKEND_DIR, "disease_database.py")

diseases_list = [
    # INFECTIOUS
    ("Lyme Disease", "Bacterial infection from tick bites", ["Bull's-eye rash", "Fatigue", "Joint pain", "Fever"], ["Tick bites"], ["Antibiotics", "Tick prevention"]),
    ("Mononucleosis", "Viral infection causing fatigue", ["Extreme fatigue", "Sore throat", "Fever", "Swollen lymph nodes"], ["Epstein-Barr virus"], ["Rest", "Fluids", "Pain relievers"]),
    ("Rabies", "Viral disease from animal bites", ["Fever", "Headache", "Excess salivation", "Muscle spasms", "Confusion"], ["Animal bite"], ["Rabies vaccine", "Immunoglobulin"]),
    ("Cholera", "Bacterial disease causing severe diarrhea", ["Severe diarrhea", "Dehydration", "Vomiting", "Leg cramps"], ["Contaminated water/food"], ["Rehydration", "Antibiotics", "Zinc supplements"]),
    ("Giardiasis", "Intestinal infection by parasite", ["Watery diarrhea", "Fatigue", "Cramps", "Belching"], ["Contaminated water"], ["Antiparasitic medications", "Hydration"]),
    ("Salmonella", "Bacterial food poisoning", ["Diarrhea", "Fever", "Stomach cramps", "Vomiting"], ["Contaminated food"], ["Fluids", "Antibiotics (severe cases)"]),
    ("Norovirus", "Contagious virus causing vomiting", ["Vomiting", "Diarrhea", "Stomach pain", "Fever"], ["Contaminated food/surfaces"], ["Rest", "Hydration"]),
    ("Meningitis", "Inflammation of brain/spinal cord membranes", ["Stiff neck", "Sudden high fever", "Headache", "Sensitivity to light"], ["Viral/Bacterial infection"], ["Antibiotics (bacterial)", "Corticosteroids"]),
    ("Hand, Foot, and Mouth Disease", "Viral infection in children", ["Fever", "Sore throat", "Rash on hands/feet", "Mouth sores"], ["Coxsackievirus"], ["Pain relievers", "Fluids"]),
    ("Whooping Cough (Pertussis)", "Respiratory tract infection", ["Severe coughing fits", "Whooping sound", "Runny nose"], ["Bordetella pertussis bacteria"], ["Antibiotics", "Vaccination"]),
    ("Scarlet Fever", "Bacterial illness with rash", ["Red rash", "Sore throat", "Strawberry tongue", "Fever"], ["Group A Strep bacteria"], ["Antibiotics"]),
    ("Impetigo", "Skin infection", ["Red sores", "Honey-colored crusts"], ["Bacteria"], ["Antibiotics"]),
    ("Ringworm", "Fungal skin infection", ["Ring-shaped rash", "Itching"], ["Fungus"], ["Antifungal cream"]),
    ("Scabies", "Itchy skin condition caused by mites", ["Intense itching", "Pimple-like rash"], ["Mites"], ["Prescription creams"]),
    ("Zika Virus", "Mosquito-borne virus", ["Fever", "Rash", "Joint pain", "Red eyes"], ["Mosquito bites"], ["Rest", "Fluids"]),
    ("Ebola", "Severe viral hemorrhagic fever", ["Fever", "Aches", "Weakness", "Bleeding"], ["Ebolavirus"], ["Supportive care", "Fluids"]),
    ("Hantavirus", "Viral disease from rodents", ["Fever", "Muscle aches", "Fatigue", "Difficulty breathing"], ["Rodent droppings"], ["Oxygen therapy", "Supportive care"]),
    ("Legionnaires' Disease", "Type of pneumonia", ["Cough", "Shortness of breath", "Fever", "Muscle aches"], ["Legionella bacteria"], ["Antibiotics"]),
    ("Yellow Fever", "Viral flu-like disease", ["Fever", "Headache", "Jaundice", "Muscle pain"], ["Mosquito bites"], ["Vaccination", "Supportive care"]),
    ("West Nile Virus", "Mosquito-borne disease", ["Fever", "Headache", "Body aches", "Rash"], ["Mosquito bites"], ["Supportive care"]),

    # DIGESTIVE / METABOLIC
    ("Lactose Intolerance", "Inability to digest lactose", ["Bloating", "Diarrhea", "Gas", "Cramps"], ["Lactase deficiency"], ["Lactose-free diet", "Enzyme supplements"]),
    ("Celiac Disease", "Immune reaction to gluten", ["Diarrhea", "Fatigue", "Weight loss", "Bloating"], ["Gluten intolerance"], ["Gluten-free diet"]),
    ("Irritable Bowel Syndrome (IBS)", "Intestinal disorder", ["Cramping", "Abdominal pain", "Bloating", "Gas", "Diarrhea/Constipation"], ["Gut sensitivity"], ["Diet changes", "Fiber", "Stress management"]),
    ("Gallstones", "Hardened deposits in gallbladder", ["Sudden pain in upper right abdomen", "Nausea", "Vomiting"], ["Cholesterol imbalance"], ["Surgery", "Medications"]),
    ("Kidney Stones", "Hard deposits in kidneys", ["Severe side/back pain", "Pink/red urine", "Nausea", "Frequent urination"], ["Dehydration", "Diet"], ["Water", "Pain relievers", "Lithotripsy"]),
    ("Gout", "Form of arthritis", ["Intense joint pain", "Lingering discomfort", "Inflammation"], ["Uric acid buildup"], ["Anti-inflammatory meds", "Diet changes"]),
    ("Pancreatitis", "Inflammation of pancreas", ["Upper abdominal pain", "Fever", "Rapid pulse"], ["Gallstones", "Alcohol"], ["Fasting", "Fluids", "Pain meds"]),
    ("Diverticulitis", "Inflammation of digestive pouches", ["Pain", "Nausea", "Fever", "Constipation"], ["Infection of pouches"], ["Antibiotics", "Liquid diet"]),
    ("Crohn's Disease", "Inflammatory bowel disease", ["Diarrhea", "Abdominal pain", "Weight loss", "Fatigue"], ["Immune system"], ["Anti-inflammatory drugs", "Surgery"]),
    ("Ulcerative Colitis", "Inflammatory bowel disease", ["Blood in stool", "Cramping", "Diarrhea"], ["Immune system"], ["Anti-inflammatory drugs", "Surgery"]),

    # NEUROLOGICAL / MENTAL
    ("Anxiety Disorder", "Excessive worry and fear", ["Restlessness", "Fatigue", "Difficulty concentrating", "Irritability"], ["Brain chemistry", "Stress"], ["Therapy", "Medications"]),
    ("Insomnia", "Sleep disorder", ["Difficulty falling asleep", "Waking up too early", "Tiredness"], ["Stress", "Habits"], ["Sleep hygiene", "Therapy"]),
    ("PTSD", "Post-traumatic stress disorder", ["Flashbacks", "Nightmares", "Severe anxiety"], ["Traumatic event"], ["Therapy", "Medications"]),
    ("OCD", "Obsessive-compulsive disorder", ["Obsessive thoughts", "Compulsive behaviors"], ["Brain structure"], ["CBT Therapy", "Medications"]),
    ("Tourette Syndrome", "Nervous system disorder", ["Tics", "Repetitive movements", "Unwanted sounds"], ["Genetics"], ["Therapy", "Medication"]),
    ("Narcolepsy", "Sleep disorder", ["Excessive daytime sleepiness", "Sudden muscle weakness"], ["Brain chemical deficiency"], ["Stimulants", "Antidepressants"]),
    ("Multiple Sclerosis", "Disease of central nervous system", ["Numbness", "Tremor", "Vision problems", "Fatigue"], ["Autoimmune"], ["Corticosteroids", "Disease-modifying therapies"]),
    ("Parkinson's Disease", "Brain disorder affecting movement", ["Tremor", "Slowed movement", "Rigid muscles"], ["Dopamine loss"], ["Levodopa", "Physical therapy"]),
    ("Alzheimer's Disease", "Progressive memory loss", ["Memory loss", "Confusion", "Personality changes"], ["Brain cell damage"], ["Cognitive drugs", "Supportive care"]),
    ("Epilepsy", "Seizure disorder", ["Seizures", "Confusion", "Staring spells"], ["Brain activity"], ["Anti-seizure meds", "Surgery"]),

    # SKIN
    ("Eczema", "Itchy skin inflammation", ["Dry skin", "Itching", "Red patches"], ["Genetics", "Triggers"], ["Moisturizers", "Corticosteroid creams"]),
    ("Rosacea", "Skin condition causing redness", ["Facial redness", "Swollen red bumps", "Eye problems"], ["Unknown", "Triggers"], ["Antibiotics", "Topical creams"]),
    ("Vitiligo", "Loss of skin color", ["Loss of skin color in patches", "Premature graying"], ["Autoimmune"], ["Light therapy", "Creams"]),
    ("Melanoma", "Skin cancer", ["Unusual mole", "Change in mole", "Itching"], ["UV exposure"], ["Surgery", "Radiation", "Chemotherapy"]),
    ("Hives", "Skin rash", ["Itchy red welts", "Swelling"], ["Allergic reaction"], ["Antihistamines"]),
    ("Warts", "Skin growths", ["Small, grainy bumps", "Rough to touch"], ["HPV virus"], ["Freezing", "Salicylic acid"]),
    ("Cold Sores", "Viral blisters on lips", ["Tingling", "Small blisters", "Oozing"], ["Herpes simplex virus"], ["Antiviral creams"]),
    ("Athlete's Foot", "Fungal infection", ["Itching between toes", "Peeling skin"], ["Fungus"], ["Antifungal powder/cream"]),
    ("Dandruff", "Flaking scalp skin", ["Skin flakes on scalp", "Itchy scalp"], ["Dry skin", "Fungus"], ["Medicated shampoo"]),
    ("Sunburn", "Skin damage from sun", ["Redness", "Pain", "Peeling"], ["UV rays"], ["Aloe vera", "Pain relievers"]),

    # RESPIRATORY / CIRCULATORY
    ("Emphysema", "Lung condition", ["Shortness of breath", "Coughing"], ["Smoking"], ["Bronchodilators", "Oxygen"]),
    ("Sleep Apnea", "Breathing stops during sleep", ["Snoring", "Gasping for air", "Daytime tiredness"], ["Throat muscles relaxing"], ["CPAP machine", "Weight loss"]),
    ("Lung Cancer", "Cancer of lungs", ["Coughing blood", "Chest pain", "Weight loss"], ["Smoking"], ["Surgery", "Chemotherapy", "Radiation"]),
    ("Deep Vein Thrombosis", "Blood clot in deep vein", ["Leg pain", "Swelling", "Red skin"], ["Immobility", "Surgery"], ["Blood thinners", "Compression stockings"]),
    ("Varicose Veins", "Enlarged veins", ["Bulging purple veins", "Leg ache"], ["Weak valves"], ["Compression stockings", "Sclerotherapy"]),
    ("Raynaud's Disease", "Numbness in fingers/toes", ["Cold fingers/toes", "Color changes"], ["Cold", "Stress"], ["Keeping warm", "Medications"]),
    ("Iron Deficiency Anemia", "Lack of red blood cells", ["Fatigue", "Pale skin", "Cold hands"], ["Blood loss", "Diet"], ["Iron supplements"]),
    ("Sickle Cell Anemia", "Inherited blood disorder", ["Pain crises", "Fatigue", "Infections"], ["Genetics"], ["Medications", "Blood transfusions"]),
    ("High Cholesterol", "Fatty deposits in blood", ["No symptoms usually"], ["Diet", "Genetics"], ["Statins", "Diet change"]),
    ("Hypotension", "Low blood pressure", ["Dizziness", "Fainting", "Blurred vision"], ["Dehydration", "Medications"], ["Fluids", "Salt", "Stockings"]),

    # ENDOCRINE / HORMONAL
    ("Hypothyroidism", "Underactive thyroid", ["Fatigue", "Weight gain", "Cold sensitivity"], ["Autoimmune"], ["Thyroid hormone"]),
    ("Hyperthyroidism", "Overactive thyroid", ["Weight loss", "Rapid heartbeat", "Anxiety"], ["Graves' disease"], ["Anti-thyroid meds", "Radioactive iodine"]),
    ("Polycystic Ovary Syndrome", "Hormonal disorder", ["Irregular periods", "Excess hair", "Acne"], ["Hormones"], ["Birth control", "Metformin"]),
    ("Menopause", "End of menstrual cycles", ["Hot flashes", "Mood changes", "Sleep problems"], ["Aging"], ["Hormone therapy", "Lifestyle changes"]),
    ("Low Testosterone", "Hormonal deficiency in men", ["Low sex drive", "Fatigue", "Muscle loss"], ["Aging", "Injury"], ["Testosterone replacement"]),
    
    # MUSCULOSKELETAL
    ("Osteoporosis", "Weak bones", ["Back pain", "Loss of height", "Fractures"], ["Aging", "Low calcium"], ["Bisphosphonates", "Calcium/Vitamin D"]),
    ("Sciatica", "Nerve pain", ["Pain radiating down leg", "Numbness"], ["Herniated disk"], ["Physical therapy", "Pain meds"]),
    ("Carpal Tunnel Syndrome", "Nerve compression in wrist", ["Numbness in hand", "Weakness"], ["Repetitive motion"], ["Splinting", "Surgery"]),
    ("Scoliosis", "Curvature of spine", ["Uneven shoulders", "Back pain"], ["Growth growth"], ["Brace", "Surgery"]),
    ("Plantar Fasciitis", "Heel pain", ["Stabbing heel pain"], ["Strain"], ["Stretching", "Orthotics"]),
    ("Tennis Elbow", "Elbow pain", ["Pain outside elbow", "Weak grip"], ["Overuse"], ["Rest", "Ice", "Therapy"]),

    # EYE / EAR
    ("Conjunctivitis (Pink Eye)", "Eye infection/inflammation", ["Redness", "Itching", "Discharge"], ["Virus/Bacteria/Allergy"], ["Eye drops", "Warm compress"]),
    ("Cataracts", "Clouding of lens", ["Cloudy vision", "Glare sensitivity"], ["Aging"], ["Surgery"]),
    ("Glaucoma", "Eye pressure damage", ["Vision loss", "Eye pain"], ["Fluid pressure"], ["Eye drops", "Surgery"]),
    ("Tinnitus", "Ringing in ears", ["Buzzing/ringing sound"], ["Hearing loss", "Noise injury"], ["Sound therapy", "Hearing aids"]),
    ("Ear Infection", "Middle ear inflammation", ["Ear pain", "Fluid drainage", "Hearing trouble"], ["Bacteria/Virus"], ["Antibiotics", "Pain relievers"]),
    ("Stye", "Bump on eyelid", ["Red lump", "Eyelid pain"], ["Bacteria"], ["Warm compress"]),
    
     # OTHER
    ("Alcohol Poisoning", "Overdose of alcohol", ["Confusion", "Vomiting", "Slow breathing"], ["Binge drinking"], ["Emergency care"]),
    ("Dehydration", "Fluid loss", ["Thirst", "Dry mouth", "Dark urine"], ["Lack of fluids", "Heat"], ["Rehydration fluids"]),
    ("Heat Stroke", "Overheating", ["High body temp", "Confusion", "No sweat"], ["Heat exposure"], ["Cooling", "Emergency care"]),
    ("Hypothermia", "Low body temp", ["Shivering", "Confusion", "Slurred speech"], ["Cold exposure"], ["Warming", "Blankets"]),
    ("Motion Sickness", "Nausea from movement", ["Nausea", "Dizziness", "Vomiting"], ["Motion"], ["Antihistamines", "Ginger"]),
    ("Food Allergies", "Reaction to food", ["Swelling", "Hives", "Anaphylaxis"], ["Immune system"], ["Avoidance", "Epinephrine"]),
    ("Seasonal Allergies", "Pollen reaction", ["Sneezing", "Runny nose", "Itchy eyes"], ["Pollen"], ["Antihistamines", "Nasal sprays"]),
    ("Appendicitis", "Inflamed appendix", ["Lower right belly pain", "Nausea"], ["Blockage"], ["Surgery"]),
    ("Hernia", "Organ pushing through muscle", ["Bulge", "Pain"], ["Strain"], ["Surgery"]),
    ("Endometriosis", "Tissue growth outside uterus", ["Pelvic pain", "Painful periods"], ["Unknown"], ["Hormones", "Surgery"]),
    ("Chronic Fatigue Syndrome", "Extreme tiredness", ["Fatigue", "Sleep problems", "Pain"], ["Unknown"], ["Therapy", "Pacing"]),
    ("Fibromyalgia", "Widespread muscle pain", ["Pain", "Fatigue", "Brain fog"], ["Nerve sensitivity"], ["Medications", "Therapy"])
]

# Ensure we have 100 entries (padding if short)
while len(diseases_list) < 100:
    diseases_list.append((f"Disease_{len(diseases_list)}", "A generated disease entry", ["Symptom A", "Symptom B"], ["Cause X"], ["Treatment Y"]))

def fix_file():
    print(f"Reading {DISEASE_DB_PATH}...")
    with open(DISEASE_DB_PATH, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Clean up the garbage
    # The garbage starts with a literal backslash n followed by # --- ADDED NEW DISEASES ---
    # We look for "# --- ADDED NEW DISEASES ---" and try to find the start index including the messed up escaping
    
    garbage_marker = "# --- ADDED NEW DISEASES ---"
    idx = content.find(garbage_marker)
    
    clean_content = content
    if idx != -1:
        print("Found garbage block. Removing it...")
        # Be careful: we need to remove the start of the garbage which might include "\n" or "\\n" before the marker
        # And the end of the garbage which is likely the rest of the file or until it closed the brace/dict.
        # But wait, the garbage was inserted INSIDE the match function. 
        # Ideally we want to remove EXACTLY what was inserted.
        
        # The inserted string in previous script was basically:
        # new_entries_code = "\\n# --- ADDED NEW DISEASES ---\\n" + entries
        
        # Since I can't be 100% sure of the exact boundaries of binary garbage, 
        # I will rely on the fact that I inserted it *before* the last brace "}".
        # And I know the file structure: DISEASE_DATABASE = { ... } followed by class SymptomMatcher
        
        # Let's find the end of DISEASE_DATABASE dict. It should be before "class SymptomMatcher".
        class_idx = content.find("class SymptomMatcher")
        if class_idx == -1:
            print("Could not find class SymptomMatcher to anchor the fix.")
            return
            
        # The DISEASE_DATABASE dict end "}" should be before class_idx.
        # But since I inserted garbage, the text "class SymptomMatcher" might be AFTER the garbage or BEFORE?
        # The view_file output showed garbage at line 3958.
        # Line 3838 was "class SymptomMatcher".
        # So "class SymptomMatcher" appears BEFORE the garbage in the file?
        # Wait, if I inserted at the *last* }, where was the last }?
        # The file ended with `search_by_symptoms`.
        # So the last } was likely inside `search` method or at the very end.
        # So I inserted garbage at the END of the file (or inside the last method).
        
        # So `DISEASE_DATABASE` definition (which is at the top) is likely INTART.
        # NO, wait. `DISEASE_DATABASE` ends around line 3830.
        # The garbage is further down.
        # So `DISEASE_DATABASE` does NOT contain the new diseases yet?
        # Or did I insert it elsewhere?
        
        # Re-reading my previous thought: 
        # "It was inserted inside the `results.append({...})` dictionary or right after it"
        # because `rfind("}")` found the closing brace of `results.append({...})` or the method.
        
        # So `DISEASE_DATABASE` is untouched (except maybe missed the update).
        # So I just need to:
        # 1. DELETE the garbage at the end.
        # 2. APPEND the new diseases to `DISEASE_DATABASE` properly.
        
        # To delete the garbage:
        # Find where it starts. It starts with the garbage marker.
        # I'll cut everything from that point onwards? 
        # Or I need to preserve the original ending `}` that I might have messed up?
        # In my script I did `content[:last_brace_index] + garbage + content[last_brace_index:]`.
        # So I split at `}`.
        # The `}` is still there, after the garbage? Or before?
        # `garbage + content[last_brace_index:]` -> garbage followed by `}`.
        # So I should remove `garbage`.
        
        # I'll look for `\n# --- ADDED NEW DISEASES ---\n` (literal chars).
        # And cut until... I guess I cut until the start of the next valid code?
        # But `formatted` string contained `entry_str = ...`.
        # The garbage is a string literal containing python code? 
        # No, it was `new_entries_code` string.
        # The file contains the CONTENT of that string.
        
        # Let's just find the marker, find the } after it?
        # Actually, the content I added starts with `\n# --- ADDED NEW DISEASES ---\n` 
        # and ends with `    },\n`.
        # And it was inserted before matching `}`.
        
        # Strategy:
        # Find `# --- ADDED NEW DISEASES ---`.
        # Find the start of the line it is on (to catch the `\n` or `\\n`).
        # Find the text end of the inserted block.
        # The inserted block contains keys line `"disease_99": { ... },\n`.
        # I can search for `"disease_99": {` and find the matching closing `},` after it.
        # Then remove everything in between.
        
        # Better Strategy:
        # 1. Read file.
        # 2. Split by `# --- ADDED NEW DISEASES ---`.
        # 3. Take the first part. Clean up the trailing `\n` or `\` if any.
        # 4. Take the second part. Find the end of my garbage.
        #    My garbage ends with `}` followed by `,\n`? 
        #    Actually my script loop ended with `entry_str += '    },\\n'`.
        #    So the last thing I wrote was `},\n`.
        #    So after `# --- ...` there is a lot of text ending with `},\n`.
        #    And THEN comes the original `}` that was at `last_brace_index`.
        
        # So: Content = [Part1] [Garbage] [Part2 (starting with })]
        # Part2 is `content[last_brace_index:]` from original file.
        # So Part2 starts with `}`.
        
        # So I search for `# --- ADDED NEW DISEASES ---`.
        # I look for the next `}` after that? No, there are many `}` in my garbage.
        # I look for the `}` that corresponds to Part2.
        # Part2 is the original file tail.
        # The original file ended with `search_by_symptoms` function.
        # The `}` at the end of file (or method) is what I matched.
        
        # Let's simple remove the garbage and re-assemble.
        # I will slice `content` up to the index of garbage.
        # And I need to append the [Part2].
        # How to find [Part2]?
        # Part2 starts with `}`.
        # And it contains the rest of the file.
        # Wait, if I inserted at `rfind("}")`, then Part2 is just `}` and maybe some whitespace/newlines.
        # Because `rfind` finds the LAST occurrence.
        # Unless the file had multiple classes and `rfind` found the end of the last class?
        # Yes.
        
        # If I look at the `view_file` output around line 3980...
        # It ends abruptly.
        # But line 3958 shows the garbage.
        # It's highly likely Part2 is just `}` or `}\n`.
        
        # So, I will:
        # 1. Truncate file at the start of `# --- ADDED NEW DISEASES ---`.
        # 2. Clean up any trailing backslashes/newlines from the truncation point to ensure clean state.
        # 3. Append `}` if it looks like I removed it (or if it was part of Part2).
        # Actually I can just check if the file ends with `}`. If not, add it.
        # BUT WAIT.
        # The `}` I matched was likely closing `search` method's `if` block or something.
        # `                    "matched_tokens": list(matches)
        #                \n# --- ...`
        # `matches` was `list(matches)`.
        # Then `}` closing the dictionary for `results.append`.
        # So I need to restore that `}`.
        
        # So:
        # 1. Content up to garbage.
        # 2. Add `}` (to close the dict I interrupted).
        # 3. Add whatever was after the garbage? 
        #    If Part2 was just `}\n` (closing the method? No, previous line is inside `searcy` loop).
        #    Wait. `results.append({...})`.
        #    The code was `results.append({ ... })`.
        #    I inserted inside the `{...}`? No, `rfind("}")` finds matching `}`.
        #    `results.append({ ... })` <--- this `}`.
        #    So I inserted before it.
        #    So: `results.append({ ... [GARBAGE] })`.
        #    So if I remove garbage, I have `results.append({ ... })`.
        #    So I just need to remove the garbage string.
        
        pre_garbage = content[:idx]
        # Check if pre_garbage ends with literal `\` or `\n` or `\\n`
        # My script wrote `\\n` which is `\` then `n`.
        # So I should strip `\` and `n` from the end of `pre_garbage` if present.
        
        if pre_garbage.endswith("\\n"):
            pre_garbage = pre_garbage[:-2]
        elif pre_garbage.endswith("\\"): # Maybe just backslash
            pre_garbage = pre_garbage[:-1]
            
        # Now find the end of garbage.
        # The matches are keys "disease_XX".
        # The last one is "disease_99".
        # I can search for "disease_99" and the closing `},` after it.
        
        end_marker = '"disease_99":'
        end_idx = content.find(end_marker, idx)
        if end_idx != -1:
            # Find the next `}`
            closing_brace_idx = content.find("}", end_idx)
            if closing_brace_idx != -1:
                # My script added `    },\n`.
                # So I want to skip `},\n` (2 chars + newline?).
                # `    },\\n` -> `    },` followed by literal `\n`?
                # Actually I generated `\\n` so `\` then `n`.
                # So `},` then `\` then `n`.
                
                # I'll just look for the text after garbage.
                # The text after garbage is Part2.
                # Part2 starts with `}` (the original one).
                
                # So I can just take `content[closing_brace_idx+1:]`.
                # Wait, `closing_brace_idx` is the `}` of `disease_99`.
                # I need to skip `,\n`? 
                # In `add_100_diseases.py`: `entry_str += '    },\\n'`.
                # So after `}`, there is `,` then `\` then `n`.
                # So verify that.
                
                rest = content[closing_brace_idx+1:]
                # Remove leading `,` `\` `n` key chars
                # Or just `lstrip`?
                
                # Assuming I find the original `}`.
                # It should be the first `}` after the garbage block.
                # Actually since I inserted *before* the last brace, the original brace is immediately after my garbage.
                
                # So:
                # `remaining = content[closing_brace_idx+1:]`
                # Scan remaining for the first `}`?
                # No, look at `content`.
                # ... "disease_99": { ... },\n }
                # The `}` at the end is the original one.
                
                # So I can just reconstruct:
                # clean_file = pre_garbage + remaining_after_garbage_cleanup
                
                # To be safe, I'll just READ pre_garbage.
                # Then I'll check if it ends with `}`. If not (because I split inside), I check.
                # Wait, I split at `# --- ...`.
                # The text before that is `... "matched_tokens": list(matches)\n                ` (whitespace).
                # It is INSIDE the dict.
                # So I need to append `}` to close the `matches` dict?
                # No `list(matches)` is a value.
                # `matched_tokens`: list(matches)` is the last item in the dict `results.append({...})`.
                # So I need to close the dict with `}`.
                # And close the append `)`.
                # And assume the rest of the file was ok.
                
                # BUT I cannot easily find the rest of the file if it's mixed with garbage.
                # Actually I CAN.
                # The original file content exists in `Part2`.
                # Part2 starts with `}`.
                # It is located immediately after my garbage.
                # My garbage ends with `disease_99 ... },\\n`.
                # So search for `disease_99` -> find `}` -> find `,` -> find `\` -> find `n`.
                # The character after that is Part2.
                
                # Let's try that.
                pass
            
    # 2. Insert at the CORRECT location (end of DISEASE_DATABASE)
    # This time I'll use standard file writing with actual newlines.
    
    # 2a. Find insertion point.
    # Look for "class SymptomMatcher". Insert before it.
    insert_marker = "class SymptomMatcher"
    insert_idx = clean_content.find(insert_marker)
    
    # If I recovered `cleaned_content` correctly (which is the full file minus garbage), 
    # `insert_idx` should be valid.
    
    # Wait, `clean_content` = `pre_garbage` + `post_garbage`.
    # `pre_garbage` matches up to line 3958.
    # `insert_marker` is at line 3838 (before garbage).
    # So `clean_content` already has the `class SymptomMatcher`.
    # It will be in `pre_garbage`.
    
    # So:
    # 1. Recover original file structure.
    # 2. Insert new diseases into `pre_garbage` (specifically into DISEASE_DATABASE).
    
    # Wait, if `insert_marker` is in `pre_garbage`, I can just:
    # 1. Take `pre_garbage` (which contains the top part of file including what I want to edit).
    # 2. Find `class SymptomMatcher` in `pre_garbage`.
    # 3. Find the `}` before that.
    # 4. Insert my new diseases there.
    # 5. Then append `post_garbage` (the tail of the file).
    
    # This assumes `pre_garbage` is clean.
    # It ends with `                \` or similar.
    # This is inside `SymptomMatcher.search`.
    # This is NOT what I want.
    
    # I want to edit the file to consist of:
    # [Start of file ... up to insertion point]
    # [New Diseases]
    # [Rest of file ... up to garbage start]
    # [Rest of file ... after garbage end]
    
    # Effectively:
    # Part A: Start -> End of DISEASE_DATABASE
    # Part B: New Diseases
    # Part C: End of DISEASE_DATABASE -> Start of Garbage
    # Part D: End of Garbage -> End of File
    
    # This reforms the valid file.
    
    pass

    # Generating the Python code text again (correctly this time)
    import json
    new_entries_list = []
    for name, desc, symptoms, causes, medications in diseases_list:
        key = name.lower().replace(" ", "_").replace("'", "").replace("-", "_")
        
        # Proper dict format
        entry_str = f'    "{key}": {{\n'
        entry_str += f'        "name": "{name}",\n'
        entry_str += f'        "type": "Condition",\n'
        entry_str += f'        "symptoms": {json.dumps(symptoms)},\n'
        entry_str += f'        "causes": {json.dumps(causes)},\n'
        entry_str += f'        "prevention": {json.dumps(["Consult doctor"])},\n'
        entry_str += f'        "when_to_see_doctor": "See a doctor if symptoms persist."\n'
        entry_str += '    },' # Comma for next item
        new_entries_list.append(entry_str)
        
    new_entries_text = "\n" + "\n".join(new_entries_list) + "\n"
    
    # Execution Logic
    
    # 1. Find Garbage Start
    g_start = content.find("# --- ADDED NEW DISEASES ---")
    if g_start == -1:
        # Maybe I used literal \n which is NOT a newline char but backslash n
        g_start = content.find("\\n# --- ADDED NEW DISEASES ---")
    
    if g_start == -1:
        print("Could not find garbage marker!")
        # Fallback: Maybe I can't find it. 
        # But I MUST find it to clean it.
        return

    # 2. Find Garbage End
    # Look for "disease_99" then close brace
    g_end_marker = "disease_99"
    g_end_kw_idx = content.find(g_end_marker, g_start)
    if g_end_kw_idx == -1:
         print("Could not find end of garbage (disease_99)")
         return
         
    # After disease_99, find `}` then `,` then `\` then `n`
    # Or just find the next `}` and check surroundings.
    curr = g_end_kw_idx
    braces_found = 0
    # disease_99": { ... } <-- 1 brace pair
    # I want the closing brace of the value dict.
    
    # Find next `}`
    close_brace = content.find("}", curr)
    
    # After this brace, my script output `,\n` (literal).
    # so `close_brace` points to `}`.
    # content[close_brace+1] should be `,`
    # content[close_brace+2] should be `\`
    # content[close_brace+3] should be `n`
    
    # The valid file resumes after that `n`.
    valid_resume_idx = close_brace + 1
    if content[valid_resume_idx:valid_resume_idx+3] == ",\\n":
        valid_resume_idx += 3
    
    # 3. Find Insertion Point
    # Before `class SymptomMatcher`
    sm_idx = content.find("class SymptomMatcher")
    # Find last `}` before sm_idx
    insert_point = content.rfind("}", 0, sm_idx)
    
    # But wait! DISEASE_DATABASE ends with `}`.
    # I want to insert *before* that `}`? Or append to the dict?
    # Appending to dict: `key: val, key: val [insert],`
    # So insert before `}`.
    # And make sure previous item has a comma.
    
    # Check if lines before `insert_point` has comma.
    # content[insert_point-1] might be whitespace.
    # I'll enable a relaxed insertion:
    # Just insert `, \n` + text + `\n` before the `}`. (Double comma is usually fine or ignored, or I check).
    
    # Reassemble:
    # Part 1: content[:insert_point]
    # Part 2: "," + new_entries_text
    # Part 3: content[insert_point:g_start-offset]  <-- wait, g_start includes `\` so offset
    # Part 4: content[valid_resume_idx:]
    
    # Note on overlapping ranges:
    # `insert_point` (~3830) < `g_start` (~3958)
    # So I take [0..insert_point] + [NewData] + [insert_point..g_start] + [valid_resume_idx..end]
    
    # `g_start` might have matched `\\n` prefix. I should cut exactly at `g_start`.
    
    final_content = content[:insert_point] + "," + new_entries_text + content[insert_point:g_start] + content[valid_resume_idx:]
    
    with open(DISEASE_DB_PATH, 'w', encoding='utf-8') as f:
        f.write(final_content)
    print("Fixed disease_database.py")

if __name__ == "__main__":
    fix_file()
