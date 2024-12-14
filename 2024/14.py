import re, math, copy, crm, time

width = 101
height = 103

regex = r'([-]?\d+)'

def variance(nums):
    mean = sum(nums)/len(nums)
    return sum([(x-mean)**2 for x in nums])/(len(nums)-1)

def disp(data):
    locs = [[x[0],x[1]] for x in data]
    for h in range(height):
        out = ""
        for w in range(width):
            if [w,h] in locs:
                out += str(locs.count([w,h]))
            else:
                out += "."
        print(out)
    print("\n")
        
def safety_factor(data):
    bot_counts = [0,0,0,0]
    for line in data:
        if line[0] < width//2 and line[1]<height//2:
            bot_counts[0] += 1
        elif line[0] < width//2 and line[1]>height//2:
            bot_counts[1] += 1
        elif line[0] > width//2 and line[1]<height//2:
            bot_counts[2] += 1
        elif line[0] > width//2 and line[1]>height//2:
            bot_counts[3] += 1
    return math.prod(bot_counts)

def n_steps(data,n):
    xs = [(line[0]+n*line[2])%width for line in data]
    ys = [(line[1]+n*line[3])%height for line in data]
    return list(zip(xs,ys))

data = []
with open("14.txt") as file:
    for line in file:
        data.append([int(x) for x in re.findall(regex, line)])

#Part 1
print(safety_factor(n_steps(data,100)))

#Part 2
best_x = 10**10
best_y = 10**10
for step_count in range(103):
    pos = n_steps(data,step_count)
    x_var = variance([line[0] for line in pos])
    y_var = variance([line[1] for line in pos])
    if x_var < best_x:
        best_x = x_var
        x_count = step_count
    if y_var < best_y:
        best_y = y_var
        y_count = step_count

steps = crm.findMinX([101,103],[int(x_count),int(y_count)],2)
print(steps)

#disp(n_steps(data,steps))