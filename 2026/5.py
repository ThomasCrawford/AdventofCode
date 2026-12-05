data = "[0->9] [oct] [1->9] [*6] [7] [bksp] [5] [*9] [/2]"
data = [x[1:-1] for x in data.split()]

def step(val,button):
    if button == "oct":
        out = str(oct(val))[2:]
    elif button == "bksp":
        if len(str(val)) <=1:
            return 0
        else:
            return int(str(val)[:-1])
    elif "->" in button:
        x,y = button.split("->")
        return int(str(val).replace(x,y))
    elif "/" in button:
        return val//int(button[1:])
    elif "*" in button:
        out = str(val*int(button[1:]))
    else:
        out = str(val)+str(button)
    if len(out)>4:
        return val
    else:
        return int(out)

solved = set([0])
this_gen = set([0])

for _ in range(3):
    nex_gen = set()
    for x in this_gen:
        for button in data:
            nex_gen.add(step(x,button))
    solved = solved | this_gen
    this_gen = set([x for x in nex_gen if x not in solved])
solved = solved | this_gen

print(sum(solved))

######

solved = set([0])
this_gen = set([0])

while this_gen:
    nex_gen = set()
    for x in this_gen:
        for button in data:
            nex_gen.add(step(x,button))
    solved = solved | this_gen
    this_gen = set([x for x in nex_gen if x not in solved])
    
print(sum(solved))


