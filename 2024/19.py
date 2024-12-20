from functools import cache


@cache
def versions(word):
	if not word:
		return 1
	ans = 0
	for d in dic:
		l = len(d)
		if d == word[:l]:
			ans += versions(word[l:])
	return ans

data = []
with open("19.txt") as file:
	for line in file:
		data.append(line.strip().split(", "))
		
dic = data[0]
needed = [x[0] for x in data[2:] ]


d = [result for x in needed if (result := versions(x))]

#print(versions.cache_info())
print(len(d))
print(sum(d))


