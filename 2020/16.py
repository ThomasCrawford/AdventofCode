rules = []
my_ticket = []
nearby_tickets = []

with open("16.txt") as file:
    for line in file:
        line = line.strip()
        if not line:
            continue
        if line.startswith("your ticket:"):
            my_ticket = list(map(int, next(file).strip().split(",")))
        elif line.startswith("nearby tickets:"):
            for nearby in file:
                nearby_tickets.append(list(map(int, nearby.strip().split(","))))
        else:
            field, ranges = line.split(": ")
            range1, range2 = ranges.split(" or ")
            rules.append((field, [tuple(map(int, r.split("-"))) for r in (range1, range2)]))


valid_nums = {
    num
    for rule in rules
    for low,high in rule[1]
    for num in range(low,high+1)
}

ans1 = sum(
    num for ticket in nearby_tickets 
    for num in ticket
    if num not in valid_nums
)
print(ans1)


nearby_tickets = [ticket for ticket in nearby_tickets if all(num in valid_nums for num in ticket)]
tickets = list(zip(*nearby_tickets))

field_count = len(rules)

def check (num, rule):
    _,ranges = rule
    return any(low<= num <= high for low,high in ranges)

pos_to_meaning = {i:[] for i in range(field_count)}

for position in range(field_count):
    for potential_meaning in range(field_count):
        if all(check(num, rules[potential_meaning]) for num in tickets[position]):
            pos_to_meaning[position]=pos_to_meaning[position]+[potential_meaning]
            
print(pos_to_meaning)

final = {}
while len(final)<field_count:
    for i in pos_to_meaning.keys():
        if len(pos_to_meaning[i])==1:
            val = pos_to_meaning[i][0]
            final[i]=val
            for x in pos_to_meaning.values():
                if val in x:
                    x.remove(val)

ans2 = 1
for pos in range(field_count):
    if final[pos]<6:
        ans2 *= my_ticket[pos]
print(ans2)
