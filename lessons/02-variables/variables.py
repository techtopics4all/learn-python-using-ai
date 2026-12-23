# A variable is a name for a value
name = "Asha"         # str: text
age = 17              # int: a whole number
height = 1.62         # float: a decimal number
is_student = True     # bool: True or False

print(name, age, height, is_student)
print(type(name), type(age))
print(type(height), type(is_student))

# Variables can change
age = age + 1
print("Next year:", age)

# f-strings put values inside text
print(f"{name} is {age} and {height} m tall.")

# Converting between types
text = "42"
number = int(text)
print(number + 8)
print(text + "8")
print(7 / 2, 7 // 2)
