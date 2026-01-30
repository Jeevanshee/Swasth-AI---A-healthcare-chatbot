import requests
import csv
import json
import io
import collections

BASE_URL = "https://raw.githubusercontent.com/sohamvsonar/Disease-Prediction-and-Medical-Recommendation-System/master/dataset"

FILES = {
    "description": "description.csv",
    "training": "Training.csv",
    "precautions": "precautions_df.csv",
    "medications": "medications.csv",
    "diets": "diets.csv"
}

OUTPUT_FILE = "backend/medical_data.json"

def fetch_csv(filename):
    url = f"{BASE_URL}/{filename}"
    print(f"Fetching {url}...")
    try:
        response = requests.get(url)
        response.raise_for_status()
        return list(csv.DictReader(io.StringIO(response.text)))
    except Exception as e:
        print(f"Error fetching {filename}: {e}")
        return []

def clean_name(name):
    return name.strip().lower()

def ingest_data():
    disease_map = collections.defaultdict(lambda: {
        "description": "",
        "symptoms": set(),
        "precautions": [],
        "medications": [],
        "diets": []
    })

    # 1. Load Descriptions
    data = fetch_csv(FILES["description"])
    for row in data:
        name = row.get("Disease", "").strip()
        desc = row.get("Description", "").strip()
        if name:
            disease_map[clean_name(name)]["description"] = desc
            # Store original name case for display if needed, but key by lower
            disease_map[clean_name(name)]["display_name"] = name

    # 2. Load Symptoms from Training.csv
    # This csv defines columns as symptoms and rows as samples. 
    # Valid columns are those with value '1'.
    data = fetch_csv(FILES["training"])
    if data:
        # Get all symptom column names (exclude prognosis)
        symptom_cols = [k for k in data[0].keys() if k != "prognosis"]
        
        for row in data:
            name = row.get("prognosis", "").strip()
            if not name: continue
            
            key = clean_name(name)
            # Add symptoms that are present (value '1')
            for sym in symptom_cols:
                if row.get(sym) == '1':
                    disease_map[key]["symptoms"].add(sym.replace("_", " "))

    # 3. Load Precautions
    data = fetch_csv(FILES["precautions"])
    for row in data:
        name = row.get("Disease", "").strip()
        if not name: continue
        
        precs = []
        for k, v in row.items():
            if k != "Disease" and v and v.strip():
                precs.append(v.strip())
        
        if precs:
            disease_map[clean_name(name)]["precautions"] = precs

    # 4. Load Medications
    data = fetch_csv(FILES["medications"])
    for row in data:
        name = row.get("Disease", "").strip()
        if not name: continue
        
        # Structure might be "Disease", "Medication" (as string list string)
        # Detailed check of csv format via fetch needed if it differs, but assuming standard
        # The verify step only checked existence. 
        # Inspecting likely content: Disease, Medication (JSON string or list)
        meds = row.get("Medication", "")
        if meds:
            import ast
            try:
                # Often stored as python list string "['a', 'b']"
                med_list = ast.literal_eval(meds)
                if isinstance(med_list, list):
                     disease_map[clean_name(name)]["medications"] = med_list
                else:
                     disease_map[clean_name(name)]["medications"] = [meds]
            except:
                disease_map[clean_name(name)]["medications"] = [meds]

    # 5. Load Diets
    data = fetch_csv(FILES["diets"])
    for row in data:
        name = row.get("Disease", "").strip()
        if not name: continue
        
        diet = row.get("Diet", "")
        if diet:
             import ast
             try:
                diet_list = ast.literal_eval(diet)
                if isinstance(diet_list, list):
                     disease_map[clean_name(name)]["diets"] = diet_list
                else:
                     disease_map[clean_name(name)]["diets"] = [diet]
             except:
                disease_map[clean_name(name)]["diets"] = [diet]


    # ... (Loading Soham's data ends here)
    
    # 6. Load Semi-Detailed (Dhimmel)
    DHIMMEL_URL = "https://raw.githubusercontent.com/dhimmel/het.io-rep-data/master/browser-tables/diseases.json"
    print(f"Fetching {DHIMMEL_URL}...")
    try:
        resp = requests.get(DHIMMEL_URL)
        if resp.status_code == 200:
            d_data = resp.json()
            cols = d_data['columns']
            name_idx = cols.index('disease_name')
            desc_idx = cols.index('description')
            
            for row in d_data['data']:
                name = row[name_idx]
                desc = row[desc_idx]
                key = clean_name(name)
                
                if key not in disease_map:
                    disease_map[key]["description"] = desc
                    disease_map[key]["display_name"] = name
                    disease_map[key]["source"] = "dhimmel"
                elif not disease_map[key]["description"] and desc:
                     disease_map[key]["description"] = desc

    except Exception as e:
        print(f"Error fetching Dhimmel: {e}")

    # 7. Load Basic (Shivanshu)
    SHIVANSHU_URL = "https://raw.githubusercontent.com/Shivanshu-Gupta/web-scrapers/master/medical_ner/medicinenet-diseases.json"
    print(f"Fetching {SHIVANSHU_URL}...")
    try:
        resp = requests.get(SHIVANSHU_URL)
        if resp.status_code == 200:
            s_data = resp.json()
            if isinstance(s_data, list):
                for item in s_data:
                    name = item.get('disease') or item.get('name')
                    if not name: continue
                    key = clean_name(name)
                    
                    if key not in disease_map:
                        disease_map[key]["display_name"] = name
                        disease_map[key]["source"] = "shivanshu"
    except Exception as e:
        print(f"Error fetching Shivanshu: {e}")


    # Construct Final List
    final_data = []
    print(f"Processing {len(disease_map)} diseases...")
    
    for key, info in disease_map.items():
        name = info.get("display_name", key.capitalize())
        desc = info["description"]
        
        # Check if detailed
        has_details = info["symptoms"] or info["precautions"] or info["medications"] or info["diets"]
        
        if has_details:
            symptoms = ", ".join(sorted(list(info["symptoms"]))) if info["symptoms"] else "Not specified"
            precautions = ", ".join(info["precautions"]) if info["precautions"] else "Not specified"
            medications = ", ".join(info["medications"]) if info["medications"] else "Not specified"
            diets = ", ".join(info["diets"]) if info["diets"] else "Not specified"
            
            text_block = f"""
Disease: {name}
Description: {desc}
Symptoms: {symptoms}
Causes/Precautions: {precautions}
Medications: {medications}
Dietary Recommendations: {diets}
""".strip()
        elif desc:
             text_block = f"""
Disease: {name}
Description: {desc}
Note: Detailed symptoms and treatment information is not available in the current database.
""".strip()
        else:
             text_block = f"""
Disease: {name}
Note: Only the disease name is available in the records. Detailed description, symptoms, and treatment are missing. Please consult a doctor.
""".strip()
        
        final_data.append({
            "name": name,
            "text": text_block
        })
        
    print(f"Generated {len(final_data)} detailed entries.")
    
    with open(OUTPUT_FILE, 'w') as f:
        json.dump(final_data, f, indent=2)
    print(f"Saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    ingest_data()
