
import os

def repair_database():
    db_path = "disease_database.py"
    new_data_path = "new_diseases_data.py"
    
    with open(db_path, "r", encoding="utf-8") as f:
        content = f.read()
        
    # 1. Clean up the corruption at the end
    # Look for the broken line
    broken_str = 'response += f"## When to See a Doctor\\n{disease_info[\'when_to_see_doctor\'],'
    start_idx = content.find(broken_str)
    
    if start_idx == -1:
        print("Could not find the specific corruption start. Checking file state...")
        # Fallback or exit
        # trying a shorter match
        broken_str_short = 'response += f"## When to See a Doctor'
        start_idx = content.rfind(broken_str_short)
        if start_idx == -1:
             print("Critical: Cannot find the broken function. Aborting.")
             return
    
    # Find where the injected dictionary ends
    # It ends before the line: response += "---\n"
    recovery_marker = 'response += "---\\n"'
    end_idx = content.find(recovery_marker, start_idx)
    
    if end_idx == -1:
        print("Could not find recovery marker.")
        # Debug: print what we see
        print("Tail of file:", content[-200:])
        return

    # We need to backtrack from end_idx to find the closing quote of the f-string
    # The corrupted block ends with `}\n\n"` followed by indentation maybe?
    # Let's just find the last `"` before end_idx
    quote_idx = content.rfind('"', start_idx, end_idx)
    if quote_idx == -1:
         print("Could not find closing quote.")
         return
         
    # The suffix starts AFTER the quote
    suffix = content[quote_idx+1:] 
    
    prefix = content[:start_idx]
    
    repaired_line = 'response += f"## When to See a Doctor\\n{disease_info[\'when_to_see_doctor\']}"'
    
    cleaned_content = prefix + repaired_line + suffix
    
    # 2. Insert the new diseases at the correct location
    # Find "epididymitis" block
    epi_idx = cleaned_content.find('"epididymitis": {')
    if epi_idx == -1:
        print("Could not find epididymitis.")
        return
        
    # Find the closing brace of epididymitis block
    # It ends with `    }` followed by a comma maybe?
    # In the original file, it was the last item, so maybe no comma, or maybe there was.
    # Looking at line 4322 in previous view: `    }` then line 4323 `}`.
    # So it likely DOES NOT have a comma.
    
    # We need to find `    }\n}` (closing of epididymitis and closing of db)
    # Find the first `}\n}` after epi_idx
    insert_point = cleaned_content.find('}\n}', epi_idx)
    
    if insert_point == -1:
        # Maybe indentation is different
        insert_point = cleaned_content.find('}\n}', epi_idx)
        if insert_point == -1:
             print("Could not find insertion point after epididymitis.")
             return
    
    # We insert BEFORE the `\n}` that closes the main dict.
    # So insert_point points to the `}` of epididymitis.
    # We want to insert after `}` but before `\n}`.
    
    # Actually wait. insert_point is index of `}`.
    # We want: `}, \n [NEW DATA] \n`
    
    # Let's verify what `clean_content[insert_point]` is. It is `}`.
    # So we replace `}` with `},\n` + new_content (without outer braces)
    
    with open(new_data_path, "r", encoding="utf-8") as f:
        new_data_raw = f.read()
        
    start_marker_new = "NEW_DISEASES = {"
    s_idx = new_data_raw.find(start_marker_new)
    content_to_add = new_data_raw[s_idx + len(start_marker_new):].strip()
    if content_to_add.endswith("}"):
        content_to_add = content_to_add[:-1].strip()
        
    # Perform insertion
    # We split at insert_point + 1 (after the brace)
    # cleaned_content[insert_point] is `}`
    
    final_content = cleaned_content[:insert_point+1] + ",\n    " + content_to_add + "\n" + cleaned_content[insert_point+1:]
    
    with open(db_path, "w", encoding="utf-8") as f:
        f.write(final_content)
        
    print("Repaired and updated database.")

if __name__ == "__main__":
    repair_database()
