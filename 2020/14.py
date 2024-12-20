import re
regex = r'(\d+)'


def bitmask(mask, value):
	fixed = int("".join("1" if v == "1" else "0" for v in mask),2)
	variable = int("".join("1" if v == "X" else "0" for v in mask),2)
	return fixed + (variable & value)

def addresses(mask, address):
	ones = int("".join("1" if v == "1" else "0" for v in mask),2)
	zeros =int("".join("1" if v == "0" else "0" for v in mask),2)
	xs = int("".join("1" if v == "X" else "0" for v in mask),2)
	base = (address&zeros) + ones
	out = [base + x for x in all_options(xs)]
	return out

#returns all numbers whose 1 bits are contained in the 1 bits of n
def all_options(n):
	out = [0]
	for i in range(36):
		if n & 2**i:
			new = out[:]
			new += [x + 2**i for x in out]
			out = new
	return out


data = []
with open("14.txt") as file:
	for line in file:
		a,b = line.strip().split(" = ")
		if a == "mask":
			data.append(b)
		else:
			data.append([int(x) for x in re.findall(regex,line)])

#Part 1
mem = {}
for line in data:
	if len(line)>2:
		mask = line
	else:
		mem[line[0]]= bitmask(mask, line[1])
print(sum(mem.values()))
		
		
		
#Part 2
mem = {}
for line in data:
	if len(line)>2:
		mask = line
	else:
		for m in addresses(mask,line[0]):
			mem[m]=  line[1]
print(sum(mem.values()))