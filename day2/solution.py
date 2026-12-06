with open("input.txt") as f:
    instructions = f.readline().strip()
curr_position = 0
order = {char: val for val, char in enumerate("roygbv")}
total_distance = 0
for char in instructions:
    distance = (order[char] - curr_position) % 6
    if curr_position == order[char]:
        distance = 6
    curr_position = order[char]
    total_distance += distance
print(total_distance)