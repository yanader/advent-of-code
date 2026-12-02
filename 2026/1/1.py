with open("input.txt", "r") as f:
    data = [line.strip() for line in f]

ids = {}

for d in data:
    if d in ids.keys():
        ids[d] = ids[d] + 1
    else:
        ids[d] = 1


champs = []

for id, count in ids.items():
    champs.append((id, count))

champs = sorted(champs, key=lambda x: x[1], reverse=True)

print(champs[0])
print(champs[1])
print(champs[2])

print(int(champs[0][0]) * int(champs[1][0]) * int(champs[2][0]))

print("---")

champs = sorted(champs, key=lambda x: x[1])

print(champs[0])
print(champs[1])
print(champs[2])

print(int(champs[0][0]) * int(champs[1][0]) * int(champs[2][0]))