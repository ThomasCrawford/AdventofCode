import cmath

chairs = set()
occupied = set()
directions = [1, 1+1j, 1j, -1+1j, -1, -1-1j, -1j, 1-1j]

def disp(occupied):
	for i in range(height+1):
		out = ""
		for k in range(width+1):
			if k+i*1j in occupied:
				out += "#"
			elif k+i*1j in chairs:
				out += "L"
			else:
				out += "."
		print(out)
	print("\n")

def step(occupied):
	new_occupied = set()
	for chair in chairs:
		adj_count = sum([chair+d in occupied for d in directions])
		if adj_count == 0:
			new_occupied.add(chair)
		elif adj_count < 4 and chair in occupied:
			new_occupied.add(chair)
	return new_occupied

def vis(occupied, p, d):
	n = 1
	while p + n*d in grid:
		if p+n*d in chairs:
			return p+n*d in occupied
		n += 1
	return False

def get_adj_count(occupied, p):
	return sum([vis(occupied, p, d) for d in directions ] )
		
		

def step2(occupied):
	new_occupied = set()
	for chair in chairs:
		adj_count = get_adj_count(occupied, chair)
		if adj_count == 0:
			new_occupied.add(chair)
		elif adj_count < 5 and chair in occupied:
			new_occupied.add(chair)
	return new_occupied



with open("11.txt") as file:
	chairs = set([k+i*1j for i, line in enumerate(file) for k, v in enumerate(line.strip()) if v == "L"])
with open("11.txt") as file:
	grid = set([k+i*1j for i, line in enumerate(file) for k, v in enumerate(line.strip()) ])


width = int(max([chair.real for chair in chairs]) )
height = int(max([chair.imag for chair in chairs]) )

# Part 1
new_occupied = step(occupied)
while occupied != new_occupied:
	occupied = new_occupied
	new_occupied = step(occupied)

print(len(new_occupied))

# Part 2
occupied = set()
new_occupied = step(occupied)
while occupied != new_occupied:
	occupied = new_occupied
	new_occupied = step2(occupied)

print(len(new_occupied))



