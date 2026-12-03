with open("input.txt", "r") as f:
    instructions = list(f.read())

print(list(instructions))

# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
ordering = ["r", "o", "y", "g", "b", "v"]

# part 1
steps = 0
curr = "r"

for next in instructions:
    # if we're in the same section
    if ordering.index(next)>ordering.index(curr):
        steps += ordering.index(next) - ordering.index(curr)
    # if we're in the next section
    else: # walk to the end, + the index of next
        steps += 6-ordering.index(curr)+ordering.index(next)
    curr = next

print(steps)

# part 2
# sort according to [r, v, b, g, y, o]?

sorter = ["r", "v", "b", "g", "y", "o"]
instructions.sort(key=sorter.index)
print(instructions)

steps = 0
curr = "r"

for next in instructions:
    # if we're in the same section
    if ordering.index(next)>ordering.index(curr):
        steps += ordering.index(next) - ordering.index(curr)
    # if we're in the next section
    else: # walk to the end, + the index of next
        steps += 6-ordering.index(curr)+ordering.index(next)
    curr = next

print(steps)