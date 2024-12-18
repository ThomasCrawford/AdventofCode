import cmath

still_reading_map = True

get_d = {"<":-1, ">":1, "v": 1j, "^":-1j}

#def disp(boxes, p):
#	width = int(max([x.real for x in walls]))
#	height = int(max([x.imag for x in walls]))
#	for i in range(height+1):
#		out = ""
#		for k in range(width+1):
#			z = i*1j +k
#			if z in walls:
#				out += "#"
#			elif z in boxes:
#				out += "["
#			elif z-1 in boxes:
#				out += "]"
#			elif z == p:
#				out += "@"
#			else:
#				out += "."
#		print(out)

def horr_shift(boxes,p,d, moving_boxes):
	if p+d in walls:
		return "Blocked"
	elif p+d in boxes:
		moving_boxes.append(p+d)
		return horr_shift(boxes, p +2*d, d, moving_boxes)
	elif p+d-1 in boxes:
		moving_boxes.append(p+d-1)
		return horr_shift(boxes, p +2*d, d, moving_boxes)
	else:
		return moving_boxes

def vert_shift(boxes,p,d, moving_boxes):
	moveable = set()
	to_be_checked = [p+d]
	while to_be_checked:
		pos = to_be_checked.pop()
		if pos in walls:
			return "Blocked"
		elif pos in boxes:
			moveable.add(pos)
			to_be_checked.append(pos+d)
			to_be_checked.append(pos+d+1)
		elif pos-1 in boxes:
			moveable.add(pos-1)
			to_be_checked.append(pos+d -1)
			to_be_checked.append(pos+d)
	return moveable
		
def step(boxes, p, d):
	d =get_d[v]
	if d.real:
		moving_boxes = horr_shift(boxes, p, d, [])
	elif d.imag:
		moving_boxes = vert_shift(boxes, p, d, [])

	if moving_boxes == "Blocked":
		return boxes, p
	else:
		p += d
		for box in moving_boxes:
			boxes.remove(box)
		for box in moving_boxes:
			boxes.add(box + d)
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
			walls.add(2*i+k*1j)
			walls.add(2*i+1+k*1j)
		elif x=="O":
			boxes.add(2*i+k*1j)
		elif x=="@":
			p = 2*i+k*1j


#disp(boxes,p)
for line in instructions:
	for v in line:
		boxes, p = step(boxes, p, v)
#		print("Move: ",v)
#		disp(boxes,p)
#		input()
#disp(boxes,p)


ans2 = int(sum([x.real + 100*x.imag for x in boxes]))
print(ans2)
