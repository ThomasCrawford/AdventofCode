
def measure(piece):
	return [sum([x[i] == "#" for x in piece.split("\n")]) for i,_ in enumerate(piece.split("\n")[0])]

def fit(lock, key):
	return all([ sum(z) <=7 for z in zip(lock,key) ])


with open("25.txt") as file:
	content = file.read().strip()
pieces = content.split("\n\n")

locks = [measure(x) for x in pieces if x[0][0]=="#"]
keyes = [measure(x) for x in pieces if x[0][0]=="."]

ans1 = sum([fit(lock, key) for lock in locks for key in keyes])
print(ans1)