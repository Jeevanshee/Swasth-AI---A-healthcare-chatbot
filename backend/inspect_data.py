import json

try:
    with open('backend/medical_data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    print(f"Total entries: {len(data)}")
    
    detailed_count = 0
    sample_detailed = None
    sample_basic = None
    
    for item in data:
        if 'Medications' in item['text']:
            detailed_count += 1
            if not sample_detailed:
                sample_detailed = item
        else:
            if not sample_basic:
                sample_basic = item
                
    print(f"Detailed entries (with Medications in text): {detailed_count}")
    
    if sample_detailed:
        print("\n--- Detailed Sample ---")
        print(f"Name: {sample_detailed['name']}")
        print(f"Text Snippet: {sample_detailed['text'][:200]}...")
        
    if sample_basic:
        print("\n--- Basic Sample ---")
        print(f"Name: {sample_basic['name']}")
        print(f"Text Snippet: {sample_basic['text'][:200]}...")
        
except Exception as e:
    print(f"Error: {e}")
