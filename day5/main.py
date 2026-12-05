with open("input.txt", "r") as f:
    barcodes = f.read().split()

import itertools
import collections
import functools

class Controls():
    instr = "0"

    def a(self, append_val):
        if self.instr == "0":
            self.instr = append_val
        else:
            self.instr += append_val

    def m(self, multiply_val):
        self.instr = str(int(self.instr)*multiply_val)

    def d(self, divide_val):
        self.instr = str(int(self.instr) // divide_val)

    def r(self, replace_vals):
        self.instr = self.instr.replace(replace_vals[0], replace_vals[1])

    def o(self):
        self.instr = oct(int(self.instr))[2:]

    def b(self):
        if len(self.instr) == 1:
            self.instr = "0"
        else:
            self.instr = self.instr[:-1]

# example
#c = Controls()
#microwave = ['a("9")', 'm(9)', 'd(2)', 'r(("1", "9"))', 'o()', 'b()']
# my input
c = Controls()
microwave = ['*(*)', '*(("*", "*"))', '*("*")', '*(*)', '*("*")', '*()', '*(("*", "*"))', '*()', '*(*)']


all_perms = [p for i in range(4) for p in itertools.product(microwave, repeat=i)]
print(len(all_perms))
print(all_perms)


# part 1 execution
nums = set()
for perm in all_perms:
    #print(f"perm {perm}")
    c.instr = "0"
    for call in perm:
        #print(call)
        exec(f"c.{call}")
        #print(c.instr)
    #print(c.instr)
    nums.add(int(c.instr))
print(sum(list(nums)))

# part 2
# feels more like dfs
# tree construction with dict (root -> possible numbers from each of the instructions)

tree = collections.defaultdict(set)
def explore(num):
    for button in microwave:
        c.instr = num
        exec(f"c.{button}")
        if len(c.instr)<=4:
            tree[num].add(c.instr)

# while there still exist items which are not keys, explore each of the remaining items (to make them keys)
explore("0")
while True:
    # process remaining compliments 
    remaining = set(n for i, x in tree.items() for n in x if n not in tree)
    if len(remaining) == 0:
        break
    for num in remaining:
        explore(num)

print(sum([int(x) for x in tree.keys()]))