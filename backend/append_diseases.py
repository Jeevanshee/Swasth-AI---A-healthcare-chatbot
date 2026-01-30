
import os

def append_diseases():
    db_path = "disease_database.py"
    new_data_path = "new_diseases_data.py"
    
    with open(db_path, "r", encoding="utf-8") as f:
        db_content = f.read()
    
    with open(new_data_path, "r", encoding="utf-8") as f:
        new_content = f.read()
        
    # Extract the dictionary content from NEW_DISEASES
    # It starts after "NEW_DISEASES = {" and ends before the last "}"
    start_marker = "NEW_DISEASES = {"
    start_idx = new_content.find(start_marker)
    if start_idx == -1:
        print("Error: Could not find NEW_DISEASES start")
        return

    content_to_add = new_content[start_idx + len(start_marker):].strip()
    if content_to_add.endswith("}"):
        content_to_add = content_to_add[:-1].strip()
    
    # Find the last closing brace of DISEASE_DATABASE in the target file
    # We assume the file ends with the closing brace of the dictionary
    # But there might be comments or newlines
    
    # Simple heuristic: Find the last "}" in the file
    last_brace_idx = db_content.rfind("}")
    
    if last_brace_idx == -1:
         print("Error: Could not find closing brace in disease_database.py")
         return
         
    # Check if we need a comma
    # Look backwards from last_brace_idx for the last non-whitespace char
    # If it's not a comma, add one.
    
    new_db_content = db_content[:last_brace_idx] + ",\n    " + content_to_add + "\n}" + db_content[last_brace_idx+1:]
    
    with open(db_path, "w", encoding="utf-8") as f:
        f.write(new_db_content)
        
    print("Successfully appended new diseases.")

if __name__ == "__main__":
    append_diseases()
