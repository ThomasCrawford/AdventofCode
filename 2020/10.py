

data = []
with open("10.txt") as file:
	for line in file:
		data.append(int(line.strip()))
data.append(0)
data.append(max(data)+3)

data.sort()

steps = [data[i+1] - data[i] for i in range(len(data)-1)]
ans1 = steps.count(1)*steps.count(3)
print(ans1)


routes_to = {}
routes_to[0] = 1

for i in range(1,len(data)):
	s = 0
	for j in range(i):
		if data[i]-data[j] <= 3:
			s += routes_to[j]
	routes_to[i] = s

print(routes_to[len(data)-1])
	

