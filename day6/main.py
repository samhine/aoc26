with open("input.txt", "r") as f:
    connections = f.read().split()

from collections import defaultdict
from email.policy import default

tree = defaultdict(list)

# make connections mutual - easy to find edge?
for conn in connections:
    node = conn.split("-")[0]
    children = conn.split("-")[1].split(",")
    tree[node].extend(children)
    for child in children:
        tree[child].append(node)

# -- part 1 --

# corners have 2 children
corners = [node for node, children in tree.items() if len(children)==2]
print(corners)

# middle is equidistant from them all? do a bfs from each corner and find matching depth across all?
corner_maps = []
for corner in corners:
    # can construct seen from immediate connections in tree
    seen = {child: 1 for child in tree[corner]} # {"6": 7} node and distance from corner
    seen.update({corner: 0})
    while len(seen)<len(tree):
        to_search = {(s, node) for s in seen for node in tree[s] if node not in seen}
        for combo in to_search:
            seen[combo[1]] = seen[combo[0]]+1
    # put in nice format for us to find intersection
    corner_maps.append([(k, v) for k, v in seen.items()])

# need intersection of all 4 maps, should give one item which is center
print(set.intersection(*[set(x) for x in corner_maps]))

# -- part 2 -- 
# use tree to construct distances of all nodes from 1,2,3
# find distances to 2026 from 1,2,3 - should be able to use triangulation to nail down exact coords
# UPDATE: triang gives 17 different options! :D

def get_possible_answers(known_coords, look_for: str):
    distances_to= {}
    for id in known_coords.keys():
        seen = {child: 1 for child in tree[id]} # {"6": 7} node and distance from corner
        seen.update({id: 0})
        while len(seen)<len(tree):
            to_search = {(s, node) for s in seen for node in tree[s] if node not in seen}
            for combo in to_search:
                seen[combo[1]] = seen[combo[0]]+1
        distances_to[id] = seen[look_for]

    possible_coords = defaultdict(list)
    for start in known_coords:
        for x in range(distances_to[start]+1):
            y = distances_to[start]-x
            #print(distances_to[start],x,y)
            possible_coords[start].append((known_coords[start][0]+x,known_coords[start][1]+y))
            possible_coords[start].append((known_coords[start][0]-x,known_coords[start][1]+y))
            possible_coords[start].append((known_coords[start][0]+x,known_coords[start][1]-y))
            possible_coords[start].append((known_coords[start][0]-x,known_coords[start][1]-y))

    # intersection of possible coords
    results = [list(v) for k, v in possible_coords.items()]
    return set.intersection(*[set(x) for x in results])

known_coords = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35)
}
for node in tree:
    # find coords which do give us a single answer, so we can use it for quadrilation (4x triangulation?), or more if we need
    # basically we are iteratively building up known_coords so we have more info
    pos_ans = get_possible_answers(known_coords, node)
    if len(pos_ans)==1:
        known_coords[node] = list(pos_ans)[0]
        answers_2026 = get_possible_answers(known_coords, "2026")
        if len(answers_2026)==1:
            print(answers_2026)
            break
