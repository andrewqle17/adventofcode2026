from collections import Counter

with open("input.txt") as f:
    lines = f.readlines()
    lines = [int(line.strip()) for line in lines]
    counter = Counter(lines)
    ordered = counter.most_common()
    top3 = ordered[0:3]
    bottom3 = ordered[-3::]
    product = top3[0][0] * top3[1][0] * top3[2][0]
    product2 = bottom3[0][0] * bottom3[1][0] * bottom3[2][0]
    print(f"Top product: {product}")
    print(f"Bottom product: {product2}")
