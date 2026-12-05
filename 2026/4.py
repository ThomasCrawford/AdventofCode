data = []

with open('4.txt', 'r') as file:
    for line in file:
        data.append(list(line.strip().split()[0]))

def npossible(code,n):
    for step in range(n):
        x = set(code[step::n])
        x.discard('?')
        if len(x) > 1:
            return False
    return True
    
def length(code):
    for n in range(1, len(code)+1):
        if npossible(code,n):
            return n


for line in data:
    length(line)
ans1 = sum(length(line) for line in data)
print(ans1)

print(length([x for y in data for x in y]))