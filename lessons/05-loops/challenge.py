# Challenge 5: three small loops
total = 0
for n in range(1, 101):
    total += n
print("Sum of 1 to 100:", total)

for i in range(1, 6):
    print(f"7 x {i} = {7 * i}")

scores = [84, 92, 63, 75, 62]
count = 0
for score in scores:
    if score > 70:
        count += 1
print("Scores above 70:", count)
