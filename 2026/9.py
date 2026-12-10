import copy

chars = {
    "|": set([1j,-1j]),
    "-": set([1,-1]),
    "7": set([-1,1j]),
    "J": set([-1,-1j]),
    "F": set([1,1j]),
    "L": set([1,-1j]),
    "#": set([])
}

base_cost = {
    "|": 2,
    "-": 3,
    "7": 7,
    "J": 13,
    "F": 5,
    "L": 11,
    "#": 0,
    ".": 0
}

rchars = {frozenset(v):x for x,v in chars.items()}

class Trace:
    def __init__(self, z, v):
        self.z = z
        self.char = v
        self.fixed = False if v == "." else True
        self.neighbors = [] #neighbors that exist on the grid
        self.available = [] #neighbors that could possibly be connected
        self.required = [] #connections required by neighbors

    #This optimization was suggested by AI after I solved the puzzle
    def __deepcopy__(self, memo):
        new = Trace(self.z, self.char)
        new.fixed = self.fixed
        new.neighbors = self.neighbors
        new.available = self.available.copy()
        new.required = self.required.copy()
        return new
    
    def get_neighbors(self):
        for d in [1,-1,1j,-1j]:
            if self.z + d in nodes:
                self.neighbors.append(self.z+d)
        self.available = [x for x in self.neighbors] # Start with all possible neightbors in available, only remove them

    def initrequired(self):
        if self.fixed:
            for d in self.available:
                nodes[d].required.append(self.z)

    def update_avail(self):
        if self.fixed:
            self.available = [self.z + d for d in chars[self.char]]
        else:
            self.available = [other for other in self.neighbors if self.z in nodes[other].available]

    def get_shape(self):
        if self.fixed:
            return None
        if len(self.available) == 2:
            return [x - self.z for x in self.available]
        if len(self.required) == 2:
            return [x - self.z for x in self.required]
        return None
    
    def afix(self, dirs=None):
        if self.fixed:
            return
        if dirs is None:
            dirs = self.get_shape()
        if dirs is None:
            return
      
        self.char = rchars[frozenset(dirs)]
        self.fixed = True
        self.update_avail()
        for other in self.available:
            nodes[other].required.append(self.z)

        for other in self.neighbors:
            nodes[other].update_avail()
            nodes[other].afix()

    def get_cost(self):
        return base_cost[self.char]*(1+1000*int(self.z.real)+int(self.z.imag))

    def short_loop(self): # aka start, first
        if not self.fixed or self.char == "#":
            return False
        dist = 1
        previous = self.z
        current = self.available[0]
        while current != self.z:
            if not nodes[current].fixed:
                return False
            next = [x for x in nodes[current].available if x != previous][0]
            previous, current = current, next
            dist += 1

        return dist < total_length
            


nodes = {}

with open("9.txt") as file:
    for y,line in enumerate(file):
        for x,v in enumerate(line.strip()):
            nodes[x+y*1j] = Trace(x+y*1j,v)
width = int(max(z.real for z in nodes.keys()))
height = int(max(z.imag for z in nodes.keys()))
total_length = (width+1)*(height+1) - sum(x.char == "#" for x in nodes.values())

for node in nodes.values():
    node.get_neighbors()
for node in nodes.values():
    node.update_avail()
    node.initrequired()
for node in nodes.values():
    node.update_avail()

for node in nodes.values():
    node.afix()



ans1 = sum(node.get_cost() for node in nodes.values())
print(ans1)



def is_invalid(x, other): # aka, is a possible choice with one connection already set, but leads to a contradiction
    if len(nodes[x].required) !=1 or other not in nodes[x].available:
        return False
    dirs = [other-x, nodes[x].required[0]-x]
    nodes[x].afix(dirs)
    if nodes[x].short_loop() or any(len(y.available)<2 and not y.fixed for y in nodes.values()): # x is a part of a short loop or if there is an unfixed tile with fewer than 2 avialable:
        return True
    else:
        return False
    

while sum([x.char=="." for x in nodes.values()]) >0:
    for node in nodes.values():
        if len(node.required) == 1 and not node.fixed:
            # print(sum([x.char=="." for x in nodes.values()]))
            for other in node.available.copy():
                if other not in node.required:
                    backup= nodes
                    nodes = copy.deepcopy(nodes)
                    is_bad = is_invalid(node.z, other)
                    nodes = backup
                    if is_bad:
                        node.available.remove(other)
                        node.afix()



# for y in range(height+1):
#     out = ""
#     for x in range(width+1):
#         out += nodes[x+y*1j].char
#     print(out)

ans2 = sum(node.get_cost() for node in nodes.values())
print(ans2)