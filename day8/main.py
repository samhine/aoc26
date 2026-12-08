# ---- part 1 ---- 
# naive approach

seed = "abcde"
start = 60
length = 8

cycle = 1
pos = 0
while len(seed)<start+length:
    to_add = seed[pos:pos+cycle][::-1]
    seed += to_add

    pos += 1
    cycle += 1

print(seed[start-1:start-1+length])

# ---- part 2 ----
# mafs

import math

# gauss's formula (sum of 1->n)
def sum_to_n(n):
    return n * (n + 1) // 2

# since our string grows as 5+1+2+3+4... where 1,2,3,4 are our steps
# we can find the step which our target character was added using the inverse of gauss (solving for n) given the sum
def step_introduced(s):
    return math.ceil((-1 + math.sqrt(1+8*s))/2)

# we can now get the 0-indexed index of where in the step the character was added
# (steps are not 0 indexed, so there is fumbling with -1's here)
def index_of_step(s):
    return s-sum_to_n(step_introduced(s)-1)-1

# given a postion, find the original step, and the original index to find where it came from
# we can then use this to iterate on the original positions until we find a position < the original string
# (i.e. we find the original position based within our seed)
# input: non-zero indexed position
# out: zero-indexed position
def find_original_position(pos):
    interested_in = pos-num_original_chars
    step = step_introduced(interested_in)
    index = index_of_step(interested_in)
    flipped_index = (step-1)-index
    original_pos = (step-1)+flipped_index
    return original_pos


original_string = "abcde"
starting_pos = 100000000000060
length = 8

num_original_chars = len(original_string)
positions = range(starting_pos-1, starting_pos+length-1)

password = ""
for position in positions:
    while position>=num_original_chars:
        # we are searching 0-indexed positions, but find_original_position is based on 1-indexed positions, which is also returns :shrug:
        position = find_original_position(position+1)
    password = password + original_string[position]
print(password)
