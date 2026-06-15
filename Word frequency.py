passage = input("Enter a passage: ")

words = passage.lower().split()

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

top5 = sorted(frequency.items(), key=lambda x: x[1], reverse=True)

print("Top 5 Frequent Words:")

for word, count in top5[:5]:
    print(word, ":", count)