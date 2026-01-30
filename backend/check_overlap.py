from disease_database import DISEASE_DATABASE
import json

# Define the keys we tried to add (from my previous script)
NEW_KEYS = [
    "celiac_disease", "sjogrens_syndrome", "addisons_disease", "kawasaki_disease", 
    "huntingtons_disease", "hemochromatosis", "marfan_syndrome", "turner_syndrome", 
    "klinefelter_syndrome", "pcos", "endometriosis", "fibromyalgia", 
    "chronic_fatigue_syndrome", "lyme_disease", "tetanus", "rabies", "cholera", 
    "typhoid", "dengue", "malaria", "chikungunya", "zika", "yellow_fever", 
    "ebola", "hantavirus", "leptospirosis", "meningitis", "encephalitis", 
    "sepsis", "glaucoma", "cataracts", "macular_degeneration", "tinnitus", 
    "vertigo", "kidney_stones", "gout", "psoriasis", "eczema", "acne", 
    "rosacea", "alopecia_areata", "scoliosis", "osteoporosis", "sciatica", 
    "plantar_fasciitis", "carpal_tunnel", "insomnia", "sleep_apnea", 
    "narcolepsy", "restless_legs_syndrome"
]

present_count = 0
new_count = 0
duplicates = []

# Note: DISEASE_DATABASE now *includes* the updates because of the append we did.
# So we can't easily check "before" state unless we know the count.
# But we can check if the keys are in the MAIN body vs the update? No.
# Only way is to guess. 
# Actually, I can check the total count. 502.
# If I added 50 unique, it would be X + 50.
# If previous was 498. Then 4 new.
# So 46 were duplicates.

print(f"Total current diseases: {len(DISEASE_DATABASE)}")
