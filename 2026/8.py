### <Puzzle input>
seed ="bwqmgcjh"
start=1334
length=16
### </Puzzle input>

def which_round(n):
    n -= len(seed)
    round = (-1+(1+8*n)**0.5)//2
    return round +1

def prior(n):
    print(n)
    if n<len(seed):
        return seed[n]
    else:
        round = which_round(n)
        dist = (round+1)*(round)//2+len(seed)-n
        return prior(int(round+dist-2))

ans1 = ""
for i in range(start-1, start + length-1):
    ans1 += str(prior(i))
print(ans1)

##Part 2

start += 100000000000000
ans2 = ""
for i in range(start-1, start + length-1):
    ans2 += str(prior(i))
print(ans2)
