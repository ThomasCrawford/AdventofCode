from collections import defaultdict
from functools import cache
import copy

data = {}
with open("6.txt") as file:
    for line in file:
        x, y = line.strip().split("-")
        data[int(x)]= set(int(x) for x in y.split(","))

adj = defaultdict(set)
for x,ys in data.items():
    adj[x].update(ys)
    for y in ys:
        adj[y].add(x)

candidates = copy.deepcopy(adj)
while len(candidates)>1:
    removing = [x for x in candidates if len(candidates[x])<4]
    for x in removing:
        del candidates[x]
        for key in candidates.values():
            key.discard(x)
for x in candidates:
    print(x)

@cache
def dist_between(x,y):
    visited = set()
    q = set([x])
    next = set()
    for i in range(1,81):
        for a in q:
            for b in adj[a]:
                if b == y: 
                    return i
                elif b not in q and b not in visited:
                    next.add(b)
        visited.update(q)
        q=next.copy()
        next = set()

corners = [x for x in adj if len(adj[x])==2]

known={1:(47,30),
       2:(29,59),
       3:(56,35)}

def poss_locations(target, known): 
    poss=set()
    for i in range(10,70):
        for j in range(10,80):
            if all(
                abs(i-a)+abs(j-b) == dist_between(target, d) for d,(a,b) in known.items()
            ):
                poss.add((i,j))
    return(poss)

corner_loc = {}
all_poss = set()
poss_corners = {}
for corner in corners:
    poss_corners[corner] = poss_locations(corner,known)
    all_poss |= poss_corners[corner]
for corner in corners:
    for x,y in poss_corners[corner]:
        if (x+40,y) in all_poss or (x-40,y) in all_poss:
            corner_loc[corner] = (x,y)

print(poss_locations(2026,known|corner_loc))
