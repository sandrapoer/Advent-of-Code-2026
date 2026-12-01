from collections import Counter

# Find three most common IDs and multiply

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


# Find three least common IDs and multiply
least_common = counts.most_common()[::-1][:3]

print("Least common numbers:")
for number, Count in least_common:
	print(number, "->", Count)

result = least_common[0][0] * least_common[1][0] * least_common[2][0]
print("Result:", result)