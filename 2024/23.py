from itertools import combinations

data = []
cons = {}

def step(set_of_sets):
	new_set = set()
	for set1 in set_of_sets:
		for set2 in set_of_sets:
			if len(set1-set2) == 1:
				for d in set1-set2:
#					print(set1,set2,d,cons[d])
					if all([x in cons[d]  for x in set2-set1 ]):
						new_set.add(set1.union(set2))
	return new_set

def is_complete(s):
	pairs = combinations(s,2)
	for a,b in pairs:
		if a not in cons[b]:
			return False
	return True



with open("23.txt") as file:
	for line in file:
		a,b =line.strip().split("-")
		data.append([a,b])
		cons[a] = set()
		cons[b] = set()

for a,b in data:
	cons[a].add(b)
	cons[b].add(a)

trios = set()
for a in cons:
	if a[0]=="t":
		for b in cons[a]:
			for c in cons[b]:
				if c in cons[a]:
					s = frozenset([a,b,c])
					trios.add(s)
print(len(trios))


ans2 = set()
i=1
for one in cons:
	for these in set(combinations(cons[one],13-i)):
		to_check = frozenset(these).union(set([one]))
		if is_complete(to_check):
			ans2.add(to_check)
ans2 = list(list(ans2)[0])
ans2.sort()
out = ""
for l in ans2:
	out += str(l) +","
print(out[:-1])

