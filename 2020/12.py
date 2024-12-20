import cmath

data = []
with open("12.txt") as file:
	for line in file:
		data.append([ line[0] , int(line.strip()[1:]) ])


def step(p,d,inst):
	if inst[0] == "F":
		return p+d*inst[1], d
	elif inst[0] == "N":
		return p - inst[1]*1j, d
	elif inst[0] == "S":
		return p + inst[1]*1j, d
	elif inst[0] == "E":
		return p + inst[1], d
	elif inst[0] == "W":
		return p - inst[1], d
	elif inst[0] == "R":
		r = 1j**(inst[1]//90)
		return p, d*r
	elif inst[0] == "L":
		r = (-1j)**(inst[1]//90)
		return p, d*r
		
def run(data, p,d):
	for line in data:
		p,d = step(p,d,line)
	return p
	
ans = run(data,0,1)
ans1 = int(ans.imag+ans.real)
print(ans1)



