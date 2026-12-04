data = []
from itertools import combinations

with open('3.txt', 'r') as file:
    for i, line in enumerate(file):
        l = [i for i, v in enumerate(line.strip().split()[0]) if v == '#']
        data.append(l)


count1 = 0
height = len(data)
for i, line in enumerate(data):
    for j in line:
        for k in line:
            dist = k-j
            if dist > 0 and i+dist < height and k in data[i+dist] and j in data[i+dist]:
                count1 += 1
print(count1)

trees = [k+i*1j for i, line in enumerate(data) for k in line]

count2 = 0
for t1, t2 in combinations(trees, 2):
    if t1.real < t2.real and t1.imag < t2.imag and t1+(t2-t1)*1j in trees and t2+(t2-t1)*1j in trees:
        # print(t1, t2,t2-t1,(t2-t1)*1j, t1+(t2-t1)*1j, t2+(t2-t1)*1j)
        count2 += 1
        
print(count2+count1)