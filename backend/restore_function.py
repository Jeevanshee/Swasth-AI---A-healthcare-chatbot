
content_to_append = """

def format_disease_response(disease_info):
    \"\"\"
    Format disease information into a readable string for the LLM/RAG context.
    \"\"\"
    name = disease_info.get("name", "Unknown Disease")
    type_ = disease_info.get("type", "General Condition")
    symptoms = ", ".join(disease_info.get("symptoms", []))
    causes = ", ".join(disease_info.get("causes", []))
    prevention = ", ".join(disease_info.get("prevention", []))
    when_to_see = disease_info.get("when_to_see_doctor", "")

    return f\"\"\"
Disease: {name}
Type: {type_}
Symptoms: {symptoms}
Causes: {causes}
Prevention: {prevention}
When to see a doctor: {when_to_see}
\"\"\"
"""

with open('disease_database.py', 'a') as f:
    f.write(content_to_append)
