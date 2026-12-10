from collections import deque
from heapq import heappush, heappop
from itertools import count
import time

boards = []

with open("10.txt") as file:
    grids = [block.splitlines() for block in file.read().strip().split("\n\n")]
    for grid in grids:
        g = {}
        for k,line in enumerate(grid):
            for i,v in enumerate(line.strip()):
                g[i+k*1j]=v
        boards.append(g)

def disp_board(grid):
    width = int(max(z.real for z in grid))+1
    height = int(max(z.imag for z in grid))+1
    for y in range(height):
        out = ""
        for x in range(width):
            out += grid[x+y*1j]
        print(out)

dirs = [1,-1,1j,-1j]

def dist_from_s(board):
    dist = {}
    q = deque()
    for z in board:
        if board[z] == "S":
            dist[z] = [0, z]
            q.append(z)
    while q:
        z = q.popleft()
        cost, which_s = dist[z]
        for d in dirs:
            n = z + d
            if n not in dist and board.get(n, "#") != "#":
                dist[n] = [cost + 1, which_s]
                q.append(n)
    return dist

ans1 = 1
for board in boards:
    ans1 *= sum(dist_from_s(board)[z][0] for z in board if board[z]=="@")
print(ans1)

###

def get_goal(board):
    starts = []
    goals = []
    for z in board:
        if board[z]=="@":
            starts.append(z)
            goals.append(dist_from_s(board)[z][1])
    return tuple(starts),tuple(goals)

def neighbors(x, board):
    return [tuple(z if board[z+d]=="#" else z+d for z in x) for d in dirs]


# def dist_remaining(x,goal):
#     return int(max(
#         abs(z.real-g.real) + abs(z.imag-g.imag)
#         for z,g in zip(x,goal)
#         ) )

def dist_remaining(x, dist):
    return max(dist[z][0] for z in x)

def astar(board):
    dist = dist_from_s(board)
    start, goal = get_goal(board)
    q = []
    tie = count()
    heappush(q, (dist_remaining(start,dist), next(tie),0, start))

    best_cost = {start:0}

    while q:
        _,_,cost,z  = heappop(q)
        for n in neighbors(z,board):
            if n == goal:
                return cost + 1
            elif n not in best_cost or cost+1<best_cost[n]:
                best_cost[n] = cost+1
                heappush(q,(dist_remaining(n,dist)+cost+1, next(tie),cost+1, n))

s = time.time()
ans2 = 1
for b in boards:
    ans2 *= astar(b)
print(ans2)
print("Time for part 2:", time.time()-s)
# print(neighbors(((1+1j), (7+1j), (13+1j)),board))
