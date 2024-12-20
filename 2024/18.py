import heapq

width = 70
height = 70
fallen = 1024


data = []
with open("18.txt") as file:
	for line in file:
		data.append(tuple((int(x) for x in  line.strip().split(","))))

def is_passable(n):
	blocks = data[:n]
	seen = {}
	seen[(0,0)] = 0
	q = [(0,0,0)] # score, x, y
	
	while (width,height) not in seen:
		if not q:
			return False

		s,x,y = heapq.heappop(q)
		for d in [-1,1]:
			if 0<=d+x<=width and (d+x,y) not in seen and (d+x,y) not in blocks:
				seen[(d+x,y)]=s+1
				heapq.heappush(q,(s+1,d+x,y))
			if 0<=d+y<=width and (x,d+y) not in seen and (x,d+y) not in blocks:
				seen[(x,d+y)]=s+1
				heapq.heappush(q,(s+1,x,d+y))
	return seen[width,height]

print(is_passable(1024))

a = 0
b = len(data)
while a < b -1:
	p = (a+b)//2
	if is_passable(p):
		a = p
	else:
		b = p

ans2 = data[p]
print(str(ans2[0])+","+str(ans2[1]))

