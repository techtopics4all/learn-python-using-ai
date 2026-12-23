def greet(name):
    """Print a friendly greeting."""
    print(f"Hi {name}!")


def average(scores):
    """Return the average of a list of numbers."""
    if not scores:
        return 0
    return sum(scores) / len(scores)


def letter_for(score):
    """Return the letter grade for a score."""
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def stars(count=5):
    return "*" * count


scores = [84, 92, 63, 75, 62]
greet("Asha")
avg = average(scores)
print(f"Average: {avg:.1f}, letter: {letter_for(avg)}")
print("Highest:", max(scores))
print(stars(), stars(3))
