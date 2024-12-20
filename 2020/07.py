import re

target = "shiny gold"

outer_regex = re.compile(r'^(\w+ \w+) bags contain (.+)\.$')
inner_regex = re.compile(r'(\d+) (\w+ \w+) bag')


def can_contain(outer_bag, name):
	if any([name==x[1] for x in data[outer_bag]]):
		return True
	else:
		return any([can_contain(x[1],name) for x in data[outer_bag]])

def count_can_contain(name):
	return sum([can_contain(x,name) for x in data])
		

def count_inside(name):
	return sum([x[0]*count_inside(x[1]) for x in data[name]]) +1

data = {}

with open("07.txt") as file:
	for line in file:
	    match = outer_regex.match(line.strip())
	    if match:
	        outer_bag = match.group(1)
	        contents = match.group(2)
	        if contents == "no other bags":
	            data[outer_bag] = []
	        else:
	            inner_bags = inner_regex.findall(contents)
	            data[outer_bag] = [(int(count), color) for count, color in inner_bags]

print(count_can_contain(target))
print(count_inside(target)-1)
