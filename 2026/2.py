with open('2.txt', 'r') as file:
    for line in file:
        data=line.strip().split()[0]

translate = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}

data = [translate[item] for item in data]


def run(data):
    loc = 0
    total = 0
    for item in data:
        total += (item - loc-1)%6+1
        loc = item
    return total

print(run(data))

goal_order = [0,5,4,3,2,1]
new_data=sorted(data, key=lambda x: goal_order.index(x))

print(run(new_data))