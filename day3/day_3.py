TREE = '#'
GROUND = '.'

def count_squares(map):
	height = len(map)
	width = len(map[0])
	count = 0
	y = 0
	
	while y < height:
		x = 0
		while x < width:
			if map[y][x] == TREE:
				dist = 1
				while y + dist < height and x + dist < width:
					if (map[y][x + dist] == TREE
						and map[y + dist][x] == TREE
						and map[y + dist][x + dist] == TREE):
						count += 1
					dist += 1
			x += 1
		y +=1
	return count

def is_tree(map, y, x):
	if y < 0 or y >= len(map) or x < 0 or x >= len(map[0]):
		return False
	return map[y][x] == TREE

def count_rotated_squares(map):
	height = len(map)
	width = len(map[0])
	trees = []
	y = 0

	while y < height:
		x = 0
		while x < width:
			if map[y][x] == TREE:
				trees.append((y, x))
			x += 1
		y += 1
	
	count = 0
	i = 0
	while i < len(trees):
		y1, x1 = trees[i]
		j = 0
		while j < len(trees):
			if i != j:
				y2, x2 = trees[j]
				dy = y2 - y1
				dx = x2 - x1
				if (is_tree(map, y1 + dx, x1 - dy)
					and is_tree(map, y2 + dx, x2 - dy)):
					count += 1
			j += 1
		i += 1
	return count // 4
	
with open("forest.txt", "r") as file:
	map = file.read().splitlines()

print("Solution", count_squares(map))
print("Solution rotated squares", count_rotated_squares(map))
