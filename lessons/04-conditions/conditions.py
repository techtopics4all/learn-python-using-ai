score = 84
attendance = 92

# if / else: one of two paths
if score >= 60:
    print("Result: pass")
else:
    print("Result: fail")

# if / elif / else: the first true condition wins
if score >= 90:
    letter = "A"
elif score >= 80:
    letter = "B"
elif score >= 70:
    letter = "C"
elif score >= 60:
    letter = "D"
else:
    letter = "F"
print("Letter grade:", letter)

# match: pick a case for one value
match letter:
    case "A":
        comment = "Excellent"
    case "B":
        comment = "Very good"
    case "C" | "D":
        comment = "Keep going"
    case _:
        comment = "Let's practise more"
print("Comment:", comment)

# and, or, not
if score >= 80 and attendance >= 90:
    print("Honors list: yes")
if not (score < 60 or attendance < 75):
    print("Eligible for the exam")
