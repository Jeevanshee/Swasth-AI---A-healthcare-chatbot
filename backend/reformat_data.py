import json

def format_list(text_segment):
    # Tries to convert comma separated list to markdown bullets
    if ',' in text_segment:
        items = [i.strip() for i in text_segment.split(',')]
        return '\n* ' + '\n* '.join(items)
    return text_segment

def reformat():
    path = 'backend/medical_data.json'
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    formatted_count = 0
    for item in data:
        # Check if it's a detailed entry
        text = item['text']
        if 'Medications:' in text:
            # It's a structured text. Let's try to parse and pretty print it.
            # Current format is explicit "\n" joined strings.
            # We will perform string replacements to add Markdown syntax.
            
            new_text = text
            # make headers bold
            headers = ["Description:", "Symptoms:", "Causes/Precautions:", "Medications:", "Dietary Recommendations:"]
            for h in headers:
                new_text = new_text.replace(h, f"**{h}**")
                
            # Naive bullet pointing: look for lines after Symptoms and bullet them? 
            # Actually, let's just ensure headers are bold first, that's a big win.
            
            # Make Lists look better?
            # The current ingestion just pasted csv values. 
            # e.g. "Symptoms: itch, rash" -> "**Symptoms:**\n* itch\n* rash"
            
            lines = new_text.split('\n')
            final_lines = []
            for line in lines:
                found_header = False
                for h in headers:
                    if line.startswith(f"**{h}**"):
                        found_header = True
                        content = line.replace(f"**{h}**", "").strip()
                        if content:
                            final_lines.append(f"**{h}**")
                            # Split by comma and bullet
                            items = [x.strip() for x in content.split(',')]
                            for i in items:
                                if i:
                                    final_lines.append(f"* {i}")
                        else:
                             final_lines.append(line)
                        break
                if not found_header:
                    final_lines.append(line)
            
            item['text'] = "\n".join(final_lines)
            formatted_count += 1
            
    print(f"Reformatted {formatted_count} entries.")
    
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)

if __name__ == "__main__":
    reformat()
