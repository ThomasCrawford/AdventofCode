from collections import defaultdict
from sympy import Matrix, pprint, I


data = []
with open("7.txt") as file:
    for line in file:
        data.append(line.strip().split())


allvars = set()
for rule in data:
    for y in rule:
        if y.isalpha() and y not in ["and","from","between","at","is"]:
            allvars.add(y)
tags = list(allvars)
l = len(allvars)


def genrow(rule):
    out = [0]*(l+1)
    if rule[2]=="at":
        a,b = rule[3].split(",")
        out[-1]=int(a) + int(b)*I
        out[tags.index(rule[0])]=1
    elif rule[3]=="from":
        a,b = rule[2].split(",")
        out[-1]=int(a) + int(b)*I
        out[tags.index(rule[0])]=1
        out[tags.index(rule[4])]=-1
    elif rule[2]=="between":
        out[tags.index(rule[0])]=-2
        out[tags.index(rule[3])]=1    
        out[tags.index(rule[5])]=1            
    return out


rows = []
for x in data:
    rows.append(genrow(x))
A = Matrix(rows)
R,pivots = A.rref()

ans1 = R.row(pivots.index(tags.index("SHOVEL")))[-1]
print(ans1.as_real_imag())
ans2 = R.row(pivots.index(tags.index("X")))[-1]
print(ans2.as_real_imag())


