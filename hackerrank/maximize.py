def rec_cartesian_product(data, combinations, depth=0, current=None):
    if current is None:
        current = []
    if depth == len(data):
        combinations.append(current[:])
        return
    for item in data[depth]:
        current.append(item)
        rec_cartesian_product(data, combinations, depth + 1, current)
        current.pop()
    

max_sum = 0


k, m = (7, 867)
data = [
    [5, 4],
    [7, 8, 9],
    [5, 7, 8, 9, 10]
]
combinations = []
rec_cartesian_product(data, combinations)

for combination in combinations:
    current_sum = sum(x**2 for x in combination) % m
    max_sum = max(max_sum, current_sum)

print(max_sum)