import cmath

still_reading_map = True

get_d = {"<":-1, ">":1, "v": 1j, "^":-1j}

def next_open(boxes,p,d):
	if p+d in walls:
		return False
	elif p+d in boxes:
		return next_open(boxes,p+d,d)
	else:
		return p+d

def step(boxes, p, v):
	d =get_d[v]
	open_space = next_open(boxes,p,d)
	if not open_space:
		return boxes, p
	else:
		boxes.add(open_space)
		boxes.remove(p+d)
		p += d
		return boxes, p



data = []
instructions = []
with open("15.txt") as file:
	for line in file:
		if line == "\n":
			still_reading_map = False
		elif still_reading_map:
			data.append(line.strip())
		else:
			instructions.append(line.strip())

walls = set()
boxes = set()
for k, line in enumerate(data):
	for i,x in enumerate(line):
		if x=="#":
			walls.add(i+k*1j)
		elif x=="O":
			boxes.add(i+k*1j)
		elif x=="@":
			p = i+k*1j
print(boxes)

for line in instructions:
	for v in line:
		boxes, p = step(boxes, p, v)

ans1 = int(sum([x.real + 100*x.imag for x in boxes]))
print(ans1)
