from functools import cache
import re


num_loc = {\
	"A":0,\
	"0":-1,\
	"1":-2+1j,\
	"2":-1+1j,\
	"3":1j,\
	"4":-2+2*1j,\
	"5":-1+2*1j,\
	"6":2*1j,\
	"7":-2+3*1j,\
	"8":-1+3*1j,\
	"9":3*1j,\
	}

dir_loc = {\
	"A":0,\
	"^":-1,\
	"v":-1-1j,\
	"<":-2-1j,\
	">":-1j,\
}



@cache
def instructions(new_p, curr_p):
	out = ""
	change = new_p - curr_p
	blocked = int(curr_p.imag) == 0 and int(new_p.real) == -2 or \
				int(curr_p.real) == -2 and int(new_p.imag) == 0
	#left right down up, unless...
	if not blocked:
		if (z := int(change.real)) < 0:
			out += abs(z)*"<"
		if (z := int(change.imag)) < 0:
			out += abs(z)*"v"
		if (z := int(change.imag)) > 0:
			out += abs(z)*"^"
		if (z := int(change.real)) > 0:
			out += abs(z)*">"



	if blocked: #Needs to be right first, left last
		if (z := int(change.real)) > 0:
			out += abs(z)*">"
		if (z := int(change.imag)) < 0:
			out += abs(z)*"v"
		if (z := int(change.imag)) > 0:
			out += abs(z)*"^"
		if (z := int(change.real)) < 0:
			out += abs(z)*"<"
			




	return out + "A"


@cache
def short(word): #including the A
	instruction = ""
	p = 0
	for l in word:
		new_p = dir_loc[l]
		instruction += instructions(new_p,p)
		p = new_p
	return break_up(instruction)
	
def combine(dict1, dict2): # Combine two count dictionaries
	return {key: dict1.get(key, 0) + dict2.get(key, 0) for key in set(dict1) | set(dict2)}

def break_up(word): #into a dictionary of subwords to counts
	counts = {}
	for phrase in word.split("A")[:-1]:
		if not phrase + "A" in counts:
			counts[phrase + "A"] = 1
		else:
			counts[phrase + "A"] += 1
	return counts

def new_step(word_dict):
	new_dict = {}
	for word in word_dict:
		freq = word_dict[word]
		this_dict = short(word)
		scaled_dict = {key: value*freq for key, value in this_dict.items()}
		new_dict = combine(new_dict, scaled_dict)
	return new_dict

def first(word):
	instruction = ""
	p = 0
	for l in word:
		new_p = num_loc[l]
		instruction += instructions(new_p,p)
		p = new_p
	return instruction

#
#def step(word):
#	instruction = ""
#	p = 0
#	for l in word:
#		new_p = dir_loc[l]
#		instruction += instructions(new_p,p)
#		p = new_p
#	return instruction


with open("21.txt") as file:
	data = [line.strip() for line in file]


ans1 = 0
for word in data:
	ins = break_up(first(word))
	for _ in range(2):
		ins = new_step(ins)
	mul = int(re.findall(r'(\d+)',word)[0])
	total_length = sum([len(subword) * ins[subword] for subword in ins])
	ans1 += mul*total_length
print(ans1)

ans2 = 0
for word in data:
	ins = break_up(first(word))
	for _ in range(25):
		ins = new_step(ins)
	mul = int(re.findall(r'(\d+)',word)[0])
	total_length = sum([len(subword) * ins[subword] for subword in ins])
	print(word, total_length)
	ans2 += mul*total_length
print(ans2)

