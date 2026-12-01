

end_time = 2020
end_time = 30000000

data = [18,8,0,5,4,1,20]
#data = [1,3,2]

spoken = {} # number: what count was it last spoken


for i,w in enumerate(data[:-1]):
	spoken[w] = i
just_spoken = data[-1]

for i in range(len(data)-1, end_time -1):
	if just_spoken not in spoken:
		spoken[just_spoken] = i
		just_spoken = 0
	else:
		when_last = spoken[just_spoken]
		spoken[just_spoken] = i
		just_spoken = i - when_last
	print(i, just_spoken)
print(just_spoken)