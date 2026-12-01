


def combine(dict1, dict2): # Combine two count dictionaries
	return {key: dict1.get(key, 0) + dict2.get(key, 0) for key in set(dict1) | set(dict2)}

def mix(n,m):
	return (n^m)%16777216

def next_num(n):
	n = mix(n, n<<6)
	n = mix(n, n>>5)
	n = mix(n, n<<11)
	return n

def nstep(n, stepcount):
	for i in range(stepcount):
		n = next_num(n)
	return n

def step(curr_num, curr_val, diffs):
	new_num = next_num(curr_num)
	val = new_num%10
	new_diff = val-curr_val
	return new_num, val, diffs[1:] + [new_diff]
	
def get_dict(num):
	d = {}
	val = num%10
	diffs = []
	for i in range(4):
		num = next_num(num)
		new_val = num%10
		diffs.append(new_val - val)
		val = new_val
	d[tuple(diffs)] = new_val
	for i in range(2000 - 4):
		num, val, diffs = step(num, val, diffs)
		if tuple(diffs) not in d:
			d[tuple(diffs)] = val
	return d


with open("22.txt") as file:
	data = [int(x.strip()) for x in file]


ans1 = sum([nstep(x,2000) for x in data])
print(ans1)

d2 = {}
for n in data:
	d2 = combine(d2, get_dict(n))
#	print(n, d2[(-2,1,-1,3)])

ans2 = max(d2.values())

print(ans2)




