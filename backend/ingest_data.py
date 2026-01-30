import requests
import json
import os

SOURCES = [
    {
        "url": "https://raw.githubusercontent.com/dhimmel/het.io-rep-data/master/browser-tables/diseases.json",
        "type": "dhimmel"
    },
    {
        "url": "https://raw.githubusercontent.com/Shivanshu-Gupta/web-scrapers/master/medical_ner/medicinenet-diseases.json",
        "type": "shivanshu"
    },
     {
        "url": "https://raw.githubusercontent.com/younes-ammari/health-universe-hackathon/main/diseases.json",
        "type": "younes"
    }
]

OUTPUT_FILE = "backend/medical_data.json"

def ingest_data():
    all_diseases = []
    seen_names = set()

    for source in SOURCES:
        print(f"Downloading data from {source['url']}...")
        try:
            response = requests.get(source['url'])
            if response.status_code != 200:
                 # Try master if main failed, or vice versa
                alt_url = source['url'].replace('master', 'main') if 'master' in source['url'] else source['url'].replace('main', 'master')
                response = requests.get(alt_url)
            
            if response.status_code != 200:
                print(f"Failed to fetch {source['url']}")
                continue

            data = response.json()
            
            if source['type'] == 'dhimmel':
                columns = data['columns']
                name_idx = columns.index('disease_name')
                desc_idx = columns.index('description')
                for row in data['data']:
                    name = row[name_idx]
                    description = row[desc_idx]
                    if name not in seen_names:
                        text = f"{name}: {description}" if description else f"{name} is a medical condition."
                        all_diseases.append({"text": text, "name": name})
                        seen_names.add(name)

            elif source['type'] == 'shivanshu':
                # Assuming list of objects or similar. Needs inspection or robust handling.
                # Common format for scrapers is often just a list of dicts.
                if isinstance(data, list):
                    for item in data:
                        # adjustments based on likely structure
                        name = item.get('disease') or item.get('name') or item.get('title')
                        desc = item.get('overview') or item.get('description') or item.get('summary')
                        if name and name not in seen_names:
                            text = f"{name}: {desc}" if desc else f"{name}"
                            all_diseases.append({"text": text, "name": name})
                            seen_names.add(name)
            
            elif source['type'] == 'younes':
                 if isinstance(data, list):
                    for item in data:
                        name = item.get('name') 
                        desc = item.get('description')
                        if name and name not in seen_names:
                             text = f"{name}: {desc}" if desc else f"{name}"
                             all_diseases.append({"text": text, "name": name})
                             seen_names.add(name)

        except Exception as e:
            print(f"Error processing {source['url']}: {e}")

    print(f"Total processed diseases: {len(all_diseases)}")
    
    # Save to file
    with open(OUTPUT_FILE, 'w') as f:
        json.dump(all_diseases, f, indent=2)
        
    print(f"Saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    ingest_data()
