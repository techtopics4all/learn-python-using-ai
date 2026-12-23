# Lists: an ordered collection
fruits = ["apple", "banana"]
fruits.append("mango")
fruits.insert(0, "kiwi")
print(fruits, len(fruits))
print(fruits[1], "mango" in fruits)
fruits.remove("banana")
print(sorted(fruits))

# Dictionaries: keys and values
prices = {"apple": 0.5, "banana": 0.25}
prices["mango"] = 1.2
print(prices["apple"])
print(prices.get("kiwi", 0))

for item, price in prices.items():
    print(f"{item}: {price}")

# A list of dictionaries
students = [
    {"name": "Asha", "score": 92},
    {"name": "Ravi", "score": 78},
]
for s in students:
    print(s["name"], "scored", s["score"])
