with open("input.txt", "r") as f:
    forest = f.read().split()

squares = 0
width = len(forest[0])
height = len(forest)

# part 1

for x in range(width):
    for y in range(height):
        for size in range(1, min(width-x, height-y)):
            vertices = [forest[y][x], forest[y+size][x], forest[y][x+size], forest[y+size][x+size]]
            if vertices == ["#", "#", "#", "#"]:
                squares += 1

print(squares)

# part 2

from collections import defaultdict

squares = 0

# build list of trees
trees = [(x, y) for x in range(width) for y in range(height) if forest[y][x]=="#"]
print(trees)

def mirror(shape: tuple) -> tuple:
    return (-shape[1], shape[0])

# based on two mirrored l shapes, where would our fourth vertex sit
def fourth(shape1: tuple, shape2: tuple) -> tuple:
    return (shape1[0]+shape2[0], shape1[1]+shape2[1])

def tree_ref_to_tree(tree: tuple, ref:tuple):
    return (tree[0]+ref[0], tree[1]+ref[1])

# for each tree, find list of doubles that are equal "L shapes" away (mirrored?), checking if the 4th tree exists
l_shapes = defaultdict(list)
for tree in trees:
    for other_tree in trees:
        #   this is our tree      the other tree sits both higher and more left
        if (tree==other_tree) or (other_tree[0]<tree[0] and other_tree[1]<tree[1]):
            continue

        # l_shape is basically a ref to another tree
        l_shape = (other_tree[0]-tree[0], other_tree[1]-tree[1])
        l_shapes[tree].append(l_shape)

found_squares = []
for tree, refs in l_shapes.items():
    for ref in refs:
        if mirror(ref) in refs and fourth(ref, mirror(ref)) in refs:
            # have to use actual tree coords not hash, and also not care about ordering when looking up
            square = set({tree, tree_ref_to_tree(tree,ref), tree_ref_to_tree(tree, mirror(ref)), tree_ref_to_tree(tree, fourth(ref, mirror(ref)))})
            if square not in found_squares:
                squares += 1
                found_squares.append(square)

print(squares)