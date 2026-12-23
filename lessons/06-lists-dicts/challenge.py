# Challenge 6: count the words in a sentence
sentence = "the cat sat on the mat and the cat slept"

counts = {}
for word in sentence.split():
    counts[word] = counts.get(word, 0) + 1

print(counts)
print("Most common:", max(counts, key=counts.get))
