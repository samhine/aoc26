# is this cheating?
import sympy as sp

with open("input.txt", "r") as f:
    instructions = f.read().splitlines()

S = sp.Symbol
Eq = sp.Eq

# can treat the x and y as indep in simultaneous equation land
eqs = {"x": [], "y": []}
symbols = set()
for instr in instructions:
    target = S(instr.split(" is")[0])
    symbols.add(target)

    if " at " in instr:
        x, y = map(int, instr.split("at ")[1].split(","))
        eqs["x"].append(Eq(target, x))
        eqs["y"].append(Eq(target, y))
    elif " from " in instr:
        diff_coords = instr.split("is ")[1].split(" from")[0].split(",")
        base = S(instr.split("from ")[1])
        symbols.add(base)
        eqs["x"].append(Eq(target, base + int(diff_coords[0])))
        eqs["y"].append(Eq(target, base + int(diff_coords[1])))
    elif " between " in instr:
        edge_symbols = instr.split("between ")[1].split(" and ")
        symbols.add(S(edge_symbols[0]))
        symbols.add(S(edge_symbols[1]))
        midpoint = Eq(target, (S(edge_symbols[0]) + S(edge_symbols[1])) / 2)
        eqs["x"].append(midpoint)
        eqs["y"].append(midpoint)

from collections import defaultdict

order = list(symbols)
answers = defaultdict(dict)
for axis in ("x", "y"):
    solutions = sp.linsolve(eqs[axis], order)

    for idx, solution in enumerate(list(solutions)[0]):
        answers[axis][str(order[idx])] = solution

print(answers["x"]["SHOVEL"],answers["y"]["SHOVEL"])
print(answers["x"]["X"],answers["y"]["X"])