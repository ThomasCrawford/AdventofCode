from crm import findMinX

data = []
with open("13.txt") as file:
	for line in file:
		data.append(line.strip().split(","))
		
all_busses = [int(x) if x != "x" else x for x in data[1] ]
busses = [int(x) for x in data[1] if x != "x"]
start = int(data[0][0])

waits = [(bus-(start % bus) , bus) for bus in busses]
waits.sort()
#print(waits)
print(waits[0][0]*waits[0][1])


div = [ x for x in busses]
rem = [(v-i)%v for i,v in enumerate(all_busses) if v != "x"]


print(findMinX(div, rem, len(div)))
