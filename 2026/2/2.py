with open("input.txt", "r") as f:
    data = [line.strip() for line in f]

DEBUG=False

input = data[0]

distance = 0

first = 'r'
next = input[0]

colours = ['r','o','y','g','b','v']

for _ in input:
    firstIndex = colours.index(first)
    nextIndex = colours.index(_)
    if DEBUG: print(f"first:{first} {firstIndex} | next:{_} {nextIndex} | distance:{distance}")
    if firstIndex < nextIndex:
        step = nextIndex - firstIndex
        if DEBUG: print(f"step:{step}")
    elif firstIndex > nextIndex:
        step = 6 - (firstIndex - nextIndex)
        if DEBUG: print(f"step:{step}")
    else:
        step = 6
    distance = distance + step
    first = _

print(distance)