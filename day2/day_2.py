from collections import Counter

PATTERN = "roygbv"


def step_distance(pos, target):
    steps = 0
    current = pos
    while True:
        current = (current + 1) % len(PATTERN)
        steps += 1
        if PATTERN[current] == target:
            return steps, current


def solve_p2(program):
    remainder = Counter(program.strip())
    pos = 0
    total = 0
    total_moves = sum(remainder.values())

    for _ in range(total_moves):
        best_move = -1
        best_color = None
        best_next = pos

        for color, count in remainder.items():
            if count > 0:
                dist, next_pos = step_distance(pos, color)
                if dist > best_move:
                    best_move = dist
                    best_color = color
                    best_next = next_pos

        remainder[best_color] -= 1
        pos = best_next
        total += best_move

    return total


def solve(program):
    pos = 0
    total = 0

    for goal in program.strip():
        steps = 0
        while True:
            pos = (pos + 1) % len(PATTERN)
            steps += 1
            if PATTERN[pos] == goal:
                break
        total += steps
    return total


with open("colors.txt", "r", encoding="utf-8") as file:
    puzzle = file.read()

print("Solution:", solve(puzzle))
print("Solution part 2:", solve_p2(puzzle))