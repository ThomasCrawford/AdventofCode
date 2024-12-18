import heapq, random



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
				


seen = set()
seen.add((start,1))
q = []
heapq.heappush(q,(0,0,start,1))
found = False
while not found:
	s,_,p,d = heapq.heappop(q)
	if p == end:
		found = True
		print(s)
	for r in [1j, -1j]:
		if (p,d*r) not in seen:
			heapq.heappush(q,(s+1000,random.random(),p,d*r))
			seen.add((p,d*r))
		if (p+d,d) not in seen and p+d not in walls:
			heapq.heappush(q,(s+1,random.random(),p+d,d))
			seen.add((p+d,d))
	
