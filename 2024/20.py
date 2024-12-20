
cutoff = 100
max_dist = 20

#def disp(tiles):
#	width = int(max([x.real for x in walls]))
#	height = int(max([x.imag for x in walls]))
#	for i in range(height+1):
#		out = ""
#		for k in range(width+1):
#			z = i*1j +k
#			if z in walls:
#				out += "#"
#			elif z in tiles:
#				out += "O"
#			else:
#				out += "."
#		print(out)

def get_within(p,n):
	out = set()
	for a in range(-1*n,n+1):
		for b in range(-1*n, n+1):
			if abs(a) + abs(b) <= n:
				out.add(p+a+b*1j)
	return out
				
#def is_shortcut(p):
#	for d in directions:
#		for d2 in directions:
#			if p+d in dist_to_end and p+d2 in dist_to_end:
#				if abs(dist_to_end[p+d] - dist_to_end[p+d2])>= cutoff+2:
#					return True
#	return False

def man_dist(p,z):
	return int(abs((p-z).imag) + abs((p-z).real))

def is_shortcut(p,z):
	if z not in dist_to_end:
		return False
	return dist_to_end[p] >= dist_to_end[z] + cutoff + man_dist(p,z)

def shortcut_count(p):
	this = dist_to_end[p]
	return sum([is_shortcut(p,z) for z in get_within(p,max_dist)])



directions = [1,-1,1j,-1j]

walls = set()
with open("20.txt") as file:
	for k, line in enumerate(file):
		for i,x in enumerate(line):
			if x=="#":
				walls.add(i+k*1j)
			elif x=="S":
				start = i+k*1j
			elif x=="E":
				end = i+k*1j

dist_to_end = {}
dist_to_end[end] = 0
q = [end]

while q:
	now = q.pop()
	for d in directions:
		if now+d not in dist_to_end and now+d not in walls:
			dist_to_end[now+d] = dist_to_end[now]+1
			q.append(now+d)
			
base = dist_to_end[start]

#ans1 = len([x for x in walls if is_shortcut(x)])
#print(ans1)


cutoff = 100
max_dist = 2
ans1 = sum([shortcut_count(p) for p in dist_to_end])
print(ans1)

cutoff = 100
max_dist = 20
ans2 = sum([shortcut_count(p) for p in dist_to_end])
print(ans2)


