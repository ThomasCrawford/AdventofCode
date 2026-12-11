data = []

with open("11.txt") as file:
    for line in file:
        data.append(line.strip().split()[2:])

def partial(x,line):
    if line[1]=="+":
        return x+int(line[2])
    else:
        return int(line[0]) - x

def forward(x, line):
    if len(line) == 3:
        return set([partial(x,line)])
    else:
        out = set()
        if line[5] == "<":
            if x < int(line[6]):
                out.add(partial(x,line))
            else:
                out.add(x)
        if line[5] == ">":
            if x > int(line[6]):
                out.add(partial(x,line))
            else:
                out.add(x)    
        return out    

acc = {2026}
for line in data:
    new = set()
    for x in acc:
        new |= forward(x,line)
    acc = new

print(acc.pop())

#######
def merge(intervals):
    merged = []
    for a,b in sorted(intervals):
        if merged and a == merged[-1][1]+1:
            merged[-1] = (merged[-1][0],b)
        else:
            merged.append((a,b))
    return merged


def rpartial(interval, line):
    lo, hi = interval
    if line[1]=="+":
        return (lo-int(line[2]),hi-int(line[2]))
    else:
        return (int(line[0]) - hi,int(line[0]) - lo)

def step(intervals, line):
    if len(line) == 3:
        return [rpartial(interval,line) for interval in intervals]
    
    threshold = int(line[6])
    op = line[5]

    if op == "<":
        out = [(max(lo, threshold), hi) for lo, hi in intervals if hi >= threshold]
        if line[1] == "+":
            c = threshold + int(line[2])
            k = int(line[2])
            out.extend((lo - k, min(hi, c - 1) - k) for lo, hi in intervals if lo < c)
        else:
            c = int(line[0]) - threshold
            k=int(line[0])
            out.extend((k - hi, k - max(lo, c + 1)) for lo, hi in intervals if hi > c)
    else:
        out = [(lo, min(hi, threshold)) for lo, hi in intervals if lo <= threshold]
        if line[1] == "+":
            c = threshold + int(line[2])
            k = int(line[2])
            out.extend((max(lo, c + 1) - k, hi - k) for lo, hi in intervals if hi > c)
        else:
            c = int(line[0]) - threshold
            k = int(line[0])
            out.extend((k - min(hi, c - 1), k - lo) for lo, hi in intervals if lo < c)
    return merge(out)

def total(intervals):
    out = 0
    for lo,hi in intervals:
        out += hi-lo+1
    return out

acc = [(2026,2026)]
for i, line in enumerate(data[::-1]):
    acc = step(acc,line)

print(total(acc))
