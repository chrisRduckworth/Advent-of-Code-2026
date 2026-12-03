def part_1(input):
    squares = 0
    for y, line in enumerate(input):
        for x, char in enumerate(line):
            if char == "#":
                for i, char_a in enumerate(line[x+1:]):
                    if char_a == "#":
                        # we have a second tree. Check if trees exist in other two corners
                        try:
                            char_b = input[y + i + 1][x]
                            char_c = input[y + i + 1][x + i  + 1]
                            if char_b == "#" and char_c == "#":
                                squares = squares + 1
                        except:
                            pass
    return squares

def part_2(input):
    # create set of locations of trees
    trees = set()
    for y, line in enumerate(input):
        for x, char in enumerate(line):
            if char == "#":
                trees.add((x, y))

    # for each tree, choose another tree and find 
    # where the other two corners of the square would be
    # then check they're in trees

    squares = 0
    for tree in trees:
        for tree_2 in trees:
            if tree == tree_2:
                continue
            dx = tree_2[0] - tree[0]
            dy = tree_2[1] - tree[1]

            tree_3 = (tree_2[0] - dy, tree_2[1] + dx)
            tree_4 = (tree_3[0] - dx, tree_3[1] - dy)

            if tree_3 in trees and tree_4 in trees:
                squares += 1

    # each square gets counted 4 times because they have 
    # 4 corners so 4 'starts' for the square
    # NB not 16 or 12 because opposite corner makes a square
    # twice as big and other adjacent makes a square in the 
    # opposite direction
    return squares / 4

if __name__ == "__main__":
    with open("inputs/day_03.txt") as f:
        input = [s for s in f.read().splitlines()]
        print(part_1(input), "< part 1")
        print(part_2(input), "< part 2")