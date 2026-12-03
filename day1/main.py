with open("input.txt", "r") as f:
    lines = f.read().split()

from collections import defaultdict

common = defaultdict(int)

for l in lines:
    common[l] += 1

top_3 = []
for i in range(3):
    found = max(common, key=common.get)
    top_3.append(int(found))
    del common[found]

print(top_3)
print(top_3[0]*top_3[1]*top_3[2])

bottom_3 = []
for i in range(3):
    found = min(common, key=common.get)
    bottom_3.append(int(found))
    del common[found]

print(bottom_3[0]*bottom_3[1]*bottom_3[2])