# Challenge 3: first name, last name and initials
full_name = "Asha Kumar"

parts = full_name.split()
first = parts[0]
last = parts[1]
initials = first[0] + last[0]

print(parts)
print("First:", first)
print("Last:", last)
print("Initials:", initials)
print(f"Letters: {len(full_name.replace(' ', ''))}")
