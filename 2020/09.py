preamble = 25
from itertools import combinations

data = []
with open("09.txt") as file:
	for line in file:
		data.append(int(line.strip()))
		
		
def is_valid(data,i):
	combos = combinations(data[i-preamble:i],2)
	options = set(sum(pair) for pair in combos)
	return data[i] in options
	
for i in range(preamble,len(data)):
	if not is_valid(data,i):
		ans1 = data[i]
		break
print(f'Part 1: {ans1}')

s = 0
e = 1
now = sum(data[s:e])
while now != ans1:
	if now > ans1:
		s += 1
	elif now < ans1:
		e += 1
	now = sum(data[s:e])
ans2 = max(data[s:e]) + min(data[s:e])
print(ans2)
