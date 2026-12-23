# Maths operators
a = 17
b = 5
print(a + b, a - b, a * b)
print(a / b, a // b, a % b)
print(2 ** 10)
print(round(3.14159, 2))

# Comparisons give True or False
print(a > b, a == b, a != b)

# Strings
message = "  Learning Python  "
clean = message.strip()
print(len(clean), clean.upper(), clean.lower())
print(clean.replace("Python", "with AI"))
print("Py" in clean)

# Indexing and slicing
word = "Python"
print(word[0], word[-1], word[0:3], word[2:])

# Formatting numbers
average = 86.6667
print(f"Average: {average:.2f}")
print(f"{'Ravi':<6}|{92:>4}|")
