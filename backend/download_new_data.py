import requests
import json
import os

# URLs for larger datasets (using raw GitHub content from public repositories mirroring Kaggle data)
# Source: 'rashikrahman/Disease-Symptom-Prediction-Chatbot' (Verified)
DATA_SOURCES = {
    "symptom_description": "https://raw.githubusercontent.com/rashikrahman/Disease-Symptom-Prediction-Chatbot/master/Symptom_Description.csv",
    "symptom_precaution": "https://raw.githubusercontent.com/rashikrahman/Disease-Symptom-Prediction-Chatbot/master/Symptom_precaution.csv",
    "symptom_severity": "https://raw.githubusercontent.com/rashikrahman/Disease-Symptom-Prediction-Chatbot/master/Symptom-severity.csv",
    "dataset": "https://raw.githubusercontent.com/rashikrahman/Disease-Symptom-Prediction-Chatbot/master/dataset.csv"
}

def download_data():
    os.makedirs("backend/data/new_dataset", exist_ok=True)
    for name, url in DATA_SOURCES.items():
        print(f"Downloading {name} from {url}...")
        try:
            r = requests.get(url)
            if r.status_code == 200:
                with open(f"backend/data/new_dataset/{name}.csv", "wb") as f:
                    f.write(r.content)
                print(f"Saved {name}.csv")
            else:
                print(f"Failed to download {name} (Status: {r.status_code})")
        except Exception as e:
            print(f"Error downloading {name}: {e}")

if __name__ == "__main__":
    download_data()
