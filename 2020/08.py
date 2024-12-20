
class Comp():

	def __init__(self,a, program):
		self.a = a
		self.program = program
		self.p = 0
		self.ran = set()
		self.halted = False
		
		
	def step(self):
		if self.p >= len(self.program):
			self.halted = True
			return
		self.ran.add(self.p)
		line = self.program[self.p]
		operation = line[0]
		if operation == "nop":
			pass
		elif operation == "acc":
			self.a += line[1]
		elif operation == "jmp":
			self.p += line[1] -1
		self.p += 1
		
	def run(self):
		while self.p not in self.ran:
			self.step()
		return self.a
		
	def terminates(self):
		while self.p not in self.ran and not self.halted:
			self.step()
		if self.halted:
			return self.a

def flip(i, data):
	new_data = data[:]
	if data[i][0] == "nop":
		new_data[i] = ["jmp", data[i][1]]
	elif data[i][0] == "jmp":
		new_data[i] = ["nop", data[i][1]]

	comp = Comp(0,new_data)
	return comp.terminates()

data = []
with open("08.txt") as file:
	for line in file:
		a,b = line.strip().split()
		data.append([a,int(b)])
		
comp = Comp(0, data)
while comp.p not in comp.ran:
	comp.run()
print(comp.a)


for i,_ in enumerate(data):
	t = flip(i,data)
	if t:
		print(t)

