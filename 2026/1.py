data = []

with open('1.txt', 'r') as file:
    for line in file:
        data.append(line.strip())

counts = {}
for item in data:
    if item in counts:
        counts[item] += 1
    else:
        counts[item] = 1

ans1 = 1
for _ in range(3):
    m = max(counts, key=counts.get)
    ans1 *= int(m)
    del counts[m]
print(ans1)

ans2 = 1
for _ in range(3):
    m = min(counts, key=counts.get)
    ans2 *= int(m)
    del counts[m]
print(ans2)
