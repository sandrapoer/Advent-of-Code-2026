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
				
with open("forest.txt", "r") as file:
	map = file.read().splitlines()

print("Solution", count_squares(map))
