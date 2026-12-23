# Challenge 4: even or odd, and leap years
number = 7
if number % 2 == 0:
    print(number, "is even")
else:
    print(number, "is odd")

for year in [2024, 1900, 2000, 2026]:
    leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
    print(year, "leap year:", leap)
