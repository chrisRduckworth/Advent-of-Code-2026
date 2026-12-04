def find_min_instructions(barcode):
    # first strip away ? from ends, as those
    # don't effect what the instructions can be
    barcode = barcode.strip("?")

    if len(barcode) <= 1:
        # barcode is either ???? or a single letter
        return 1
    
    # we test each possible length of instructions and
    # stop when we find one that is valid
    for i in range(1, len(barcode)):
        if is_valid_length(barcode, i):
            return i

    # we've found nothing more efficient so length must be full instruction
    return len(barcode)

def is_valid_length(barcode, n):
    # checks if the barcode can have an instruction of length n

    # we do this by creating a blank instruction of length n
    # and checking where each character of the barcode would
    # go in the instruction
    # if we end up needing to have more than one character in
    # a single slot of the instruction, that is a contradiction
    # so it can't be a valid length for that barcode

    
    instruction = ["?"] * n
    for i, c in enumerate(barcode):
        c_pos = i % n # the position of c in the instruction

        if c == "?":
            # we can skip because it doesn't matter what is at 
            # c_pos
            continue

        if instruction[c_pos] not in {"?", c}:
            # there is already another character in that part of
            # the instruction, hence contradiction
            return False
        else:
            # update the instruction
            instruction[c_pos] = c

    # have found no contradictions, therefore it is valid
    # instruction = [[] for i, c in enumerate(barcode)]
    return True

def part_1(input):
    return sum([find_min_instructions(b) for b in input])

def part_2(input):
    barcode = "".join(input)
    return find_min_instructions(barcode)

if __name__ == "__main__":
    with open("inputs/day_04.txt") as f:
        input = f.read().splitlines()
        print(part_1(input), "< part 1")
        print(part_2(input), "< part 2")
