import re
import math



regex1 = r'(\w+): (\d)'
regex2 = r'(\w+) (OR|XOR|AND) (\w+) -> (\w+)'
bit_count = 45

part1x = 0
part1y = 0
rules = []

def eval(a,rule,b,c, known):
	if rule == "OR":
		return int(known[a])|int(known[b])
	elif rule == "AND":
		return int(known[a])&int(known[b])
	elif rule == "XOR":
		return int(known[a])^int(known[b])
		
def disp(dic):
	ans = [x for x in dic.items() if x[0][0] == "z"]
	ans.sort()
	out = sum([2**i if int(v[1]==1) else 0 for i,v in enumerate(ans)])
	return(out)
	
def set_in(x_or_y, n):
	known = {}
	for i in range(bit_count):
		if n & 2**i:
			known[x_or_y+str(i) if i > 9 else x_or_y+"0"+str(i)] = 1
		else:
			known[x_or_y+str(i) if i > 9 else x_or_y+"0"+str(i)] = 0
	return known

			
def run(x,y,r):
	rules = r[:]
	known = set_in("x",x) | set_in("y",y)
	while rules:
		rule = rules.pop(0)
		if rule[0] in known and rule[2] in known:
			known[rule[3]] = eval(*rule, known)
		else:
			rules.append(rule)
	return disp(known)
	

			
with open("24.txt") as file:
	for line in file:
		pair = re.findall(regex1, line)
		quad = re.findall(regex2, line)
		if pair:
			if pair[0][0][0] == "x":
				part1x +=int(pair[0][1]) * 2**int(pair[0][0][1:])
			else:
				part1y +=int(pair[0][1]) * 2**int(pair[0][0][1:])
		if quad:
			rules.append(quad[0])

ans1 = run(part1x, part1y, rules)
print(f'Part 1: {ans1}')



def get_parents(node):
	if node[0] in ["x","y"]:
		return None
	else:
		for rule in rules:
			if node in rule[:-1]:
				return rule[:-1]

def get_children(node):
	out = set()
	for rule in rules:
		if node in rule[:-1]:
			out.add(rule[-1])
	return out


candidates = set()

parents = {}
for rule in rules:
	parents[rule[-1]] = rule[:-1]

for node in parents:
	if node[0]=="z":
		a, x, b = parents[node]
		if x != "XOR":
			candidates.add(node)
			print(f"{a,x,b, node} points to a z but is not an XOR, therfore {node} is wrong ")
for rule in rules:
	a,x,b,r = rule
	if x == "XOR" and (a[0] not in ["x","y"] and r[0] not in ["z"]):
		candidates.add(r)
		print(f"{rule} is an XOR that is not adjacent to an x, y, or z, therfore it should be adjacent to a z and {r} is wrong")
	if x == "OR" and (parents[a][1] not in ["AND"]):
		candidates.add(a)
		print(f'{rule} is an OR with a #1 parent that is not an AND (it is instead {parents[a]}), therefore {a} is wrong')
	if x == "OR" and (parents[b][1] not in ["AND"]):
		candidates.add(b)
		print(f'{rule} is an OR with a #2 parent that is not an AND (it is instead {parents[b]}), therefore {b} is wrong')
		
	if x == "AND":
		for child in rules:
			if r in child[:-1] and child[1] not in ["OR"]:
				print(f'{rule} is an AND, and {r} appears in {child} which is not an OR.  Therfore {r} is wrong')
				candidates.add(r)



candidates.remove("z45")
candidates -= get_children("x00")
ans2 = list(candidates)
ans2.sort()

print("Part 2: "+"".join(x+"," for x in ans2)[:-1])

