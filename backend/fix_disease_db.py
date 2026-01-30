
# Read the file
with open("disease_database.py", "r") as f:
    lines = f.readlines()

# The corruption starts at line 9010 (index 9009)
# We want to keep lines 0 to 9009 (inclusive of index 9009, which is line 9010? No, line 9010 is the corrupted one)
# Line 9009 is "Prevention: {prevention}\n" -> this is correct.
# Line 9010 is "When to see a doctor: {when_to_see,\n" -> this is corrupted.

good_lines = lines[:9010] # 0 to 9009

# Reconstruct the end of the function
good_lines.append('When to see a doctor: {when_to_see}\n')
good_lines.append('"""\n')

with open("disease_database.py", "w") as f:
    f.writelines(good_lines)

print("Fixed disease_database.py")
