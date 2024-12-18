import heapq, random

def disp(tiles):
	width = int(max([x.real for x in walls]))
	height = int(max([x.imag for x in walls]))
	for i in range(height+1):
		out = ""
		for k in range(width+1):
			z = i*1j +k
			if z in walls:
				out += "#"
			elif z in tiles:
				out += "O"
			else:
				out += "."
		print(out)


walls = set()
with open("16.txt") as file:
	for k, line in enumerate(file):
		for i,x in enumerate(line):
			if x=="#":
				walls.add(i+k*1j)
			elif x=="S":
				start = i+k*1j
			elif x=="E":
				end = i+k*1j
				

seen = {}
seen[(start,1)] = 0
q = []

# score, _, pos, dir, tiles
heapq.heappush(q,(0,0,start,1,[start] ))
found = False
while not found:
	s,_,p,d,tiles = heapq.heappop(q)
	if p == end:
		found = s
		ans = tiles
	if (p,d) not in seen or s <= seen[(p,d)]:
		seen[(p,d)] = s
		for r in [1j, -1j]:
			if p+d*r not in walls:
				heapq.heappush(q,(s+1000,random.random(),p,d*r,tiles))

		if p+d not in walls:
			heapq.heappush(q,(s+1,random.random(),p+d,d,tiles + [p+d]))
						

for s,_,p,_,tiles in q:
	if s == found and p == end:
		ans+=tiles
#disp(ans)
print(f"Answer: {len(set(ans))}")
