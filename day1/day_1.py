from collections import Counter

with open ("day1/numbers.txt", "r") as file:
	numbers = []
	
	for line in file:
		number = int(line.strip())
		numbers.append(number)

counts = Counter(numbers)

top_three = counts.most_common(3)

print("Most common numbers:")
for number, Count in top_three:
	print(number, "->", Count)

result = top_three[0][0] * top_three[1][0] * top_three[2][0]
print("Result:", result)