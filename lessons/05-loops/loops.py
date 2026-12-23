# for with range: count from 1 to 3
for i in range(1, 4):
    print("Count:", i)

# for over a list
scores = [84, 92, 63, 75, 62]
total = 0
for score in scores:
    total += score
print("Total:", total)

# keep the best so far
highest = scores[0]
for score in scores[1:]:
    if score > highest:
        highest = score
print("Highest:", highest)

# enumerate gives a number and the item
for number, score in enumerate(scores, start=1):
    print(f"Student {number}: {score}")

# while: repeat while the condition is true
countdown = 3
while countdown > 0:
    print(countdown)
    countdown -= 1
print("Go!")
