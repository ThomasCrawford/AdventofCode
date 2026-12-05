from collections import Counter

data = set()

with open("17.txt") as file:
    for i, line in enumerate(file):
        for j, v in enumerate(line.strip()):
            if v == "#":
                data.add((i,j,0,0))
print(data)

neighbor = [(a,b,c,d) for a in [-1,0,1] for b in [-1,0,1] for c in [-1,0,1] for d in [-1,0,1]]
neighbor.remove((0,0,0,0))

def count(point, data):
    return sum(tuple(sum(pair) for pair in zip(x,point)) in data for x in d)


def step(data):
    new_data = set()
    votes = []
    for point in data:
        for d in neighbor:
            votes.append(tuple(sum(pair) for pair in zip(point,d)))
    votes = Counter(votes)
    for v in votes:
        # print(v, votes[v])
        if v in data and votes[v] in [2,3]:
            new_data.add(v)
        elif votes[v] == 3:
            new_data.add(v)
    return new_data
    
for _ in range(6):
    data = step(data)

print(len(data))
