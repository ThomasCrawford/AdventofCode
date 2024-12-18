import re
regex = r'(\d+)'


class Comp():

	def __init__(self,a, nums):
		self.a = a
		self.b = nums[0]
		self.c = nums[1]
		self.program = nums[2:]
		self.p = 0
		self.halted = False
		self.out = []
		
	def get_combo(self,op):
		if op == 4:
			return self.a
		elif op==5:
			return self.b
		elif op== 6:
			return self.c
		elif op<4:
			return op
		
	def step(self):
		if self.p >= len(self.program):
			self.halted = True
			return
		opcode = self.program[self.p]
		operand = self.program[self.p+1]
		c_operand = self.get_combo(operand)
		if opcode == 0:
			denom = 2**c_operand
			self.a //= denom
		elif opcode == 1:
			self.b ^= operand
		elif opcode == 2:
			self.b = c_operand%8
		elif opcode == 3:
			if self.a != 0:
				self.p = operand - 2
		elif opcode == 4:
			self.b ^= self.c
		elif opcode == 5:
			self.out.append(c_operand%8)
		elif opcode == 6:
			denom = 2**c_operand
			self.b = self.a // denom
		elif opcode == 7:
			denom = 2**c_operand
			self.c = self.a // denom
		self.p += 2
		
	def run(self):
		while not self.halted:
			self.step()
		return self.out

def run(a):
	comp = Comp(a,data[1:])
	return comp.run()

data = []
with open("17.txt") as file:
	for line in file:
		data += ([int(x) for x in re.findall(regex, line)])


ans1 = "".join(str(i)+"," for i in run(data[0]))
print(f'Part 1: {ans1[:-1]}')



q = [0]
newq = []

for target in data[:2:-1]:
	q = [(num + x) << 3 for num in q for x in range(8) if run(num + x)[0] == target]

#	print(f'Target: {target}')
#	for x in q:
#		print(x, bin(x)[2:])


ans2 = min(q)>>3


print(f'Part 2: {ans2}')
#print(data[3:])
#print(run(ans2))



