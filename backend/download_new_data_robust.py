import requests
import os

# Candidate URLs for each file type
SOURCES = {
    "dataset": [
        "https://raw.githubusercontent.com/itachi9604/healthcare-chatbot/master/Data/dataset.csv", 
        "https://raw.githubusercontent.com/rashikrahman/Disease-Symptom-Prediction-Chatbot/master/dataset.csv",
        "https://raw.githubusercontent.com/kaushik-jadhav01/Disease-Prediction-System/master/dataset.csv"
    ],
    "symptom_description": [
        "https://raw.githubusercontent.com/itachi9604/healthcare-chatbot/master/Data/symptom_Description.csv",
        "https://raw.githubusercontent.com/rashikrahman/Disease-Symptom-Prediction-Chatbot/master/Symptom_Description.csv",
        "https://raw.githubusercontent.com/kaushik-jadhav01/Disease-Prediction-System/master/Symptom_Description.csv"
    ],
    "symptom_precaution": [
        "https://raw.githubusercontent.com/itachi9604/healthcare-chatbot/master/Data/symptom_precaution.csv",
        "https://raw.githubusercontent.com/rashikrahman/Disease-Symptom-Prediction-Chatbot/master/Symptom_precaution.csv",
        "https://raw.githubusercontent.com/kaushik-jadhav01/Disease-Prediction-System/master/Symptom_precaution.csv"
    ],
    "symptom_severity": [
        "https://raw.githubusercontent.com/itachi9604/healthcare-chatbot/master/Data/Symptom-severity.csv",
        "https://raw.githubusercontent.com/rashikrahman/Disease-Symptom-Prediction-Chatbot/master/Symptom-severity.csv",
        "https://raw.githubusercontent.com/kaushik-jadhav01/Disease-Prediction-System/master/Symptom-severity.csv"
    ]
}

def download_robust():
    output_dir = "backend/data/new_dataset"
    os.makedirs(output_dir, exist_ok=True)
    
    headers = {"User-Agent": "Mozilla/5.0"}
    
    for key, urls in SOURCES.items():
        success = False
        for url in urls:
            try:
                print(f"Trying {url}...")
                r = requests.get(url, headers=headers)
                if r.status_code == 200:
                    filename = f"{key}.csv"
                    path = os.path.join(output_dir, filename)
                    with open(path, "wb") as f:
                        f.write(r.content)
                    print(f"SUCCESS: Saved {filename}")
                    success = True
                    break
                else:
                    print(f"Failed {url} (Status: {r.status_code})")
            except Exception as e:
                print(f"Error: {e}")
        
        if not success:
            print(f"FAILED to download {key} from any source.")

if __name__ == "__main__":
    download_robust()
