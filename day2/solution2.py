from collections import Counter

def distance(x, y):
    if x == y:
        return 6
    else:
        return (x - y) % 6


def find_best_option(remaining):
    options = [key for key, value in remaining.items() if value > 0]
    best_option = sorted(
        options, key=lambda x: distance(x, curr_position), reverse=True
    )[0]
    return best_option


with open("input.txt") as f:
    instructions = f.readline().strip()
curr_position = 0
order = {char: val for val, char in enumerate("roygbv")}
instructions = [order[char] for char in instructions]
remaining = Counter(instructions)
total_distance = 0

for i in range(len(instructions)):
    best_option = find_best_option(remaining)
    remaining[best_option] -= 1
    total_distance += distance(best_option, curr_position)
    curr_position = best_option

print(total_distance)
