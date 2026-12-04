with open("input.txt", "r") as f:
    big_barcode = f.read().replace("\n", "")
    barcodes = f.read().split()

from copy import deepcopy

# start at length 1
# for length X, pull the first X chars from the barcode and lay them across the next X chars
# if set chars clash, fail
# if ? chars clash, set them to the char
# continue until X*cycle > length(barcode)

best_instructions = []

# part2 construction
barcodes = [big_barcode]

for barcode in barcodes:
    instruction_length = 1
    while instruction_length <= len(barcode):
        test_instructions = list(barcode[:instruction_length])
        barcode_sample = list(deepcopy(barcode))
        found = True
        
        # for each overlay section (starting at the 2nd section)
        for section in range(1,(len(barcode_sample)//instruction_length)+1):
            # for each char in our test instructions
            for idx, char in enumerate(test_instructions):
                if section*len(test_instructions)+idx >= len(barcode_sample):
                    continue
                
                target_char = barcode_sample[section*len(test_instructions)+idx]
                # we only want to do something if the chars don't match
                if (target_char != char):
                    # if our instruction is wildcard, set the instruction going forward
                    if char=="?":
                        test_instructions[idx] = target_char
                    # if our target barcode char is a wildcard, assume that as our char for the rest of testing for this length
                    # resets when we move to a new instruction length LN18
                    elif target_char=="?":
                        barcode_sample[section*len(test_instructions)+idx] = char
                    else:
                        # char/char clash, break?
                        break
                    
            else:
                # section was sucessful, but we need to check the rest
                continue
            found = False
            break

            
        if found:
            best_instructions.append(test_instructions)
            break
        instruction_length += 1

print(best_instructions)
print(sum([len(intr) for intr in best_instructions]))