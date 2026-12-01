from math import prod

def part_1(input):
    uniques = list(set(input))
    counts = {n: input.count(n) for n in uniques}
    uniques.sort(key=lambda n:counts[n])

    return prod(uniques[-3:])

def part_2(input):
    uniques = list(set(input))
    counts = {n: input.count(n) for n in uniques}
    uniques.sort(key=lambda n: counts[n])

    return prod(uniques[:3])

if __name__ == "__main__":
    with open("inputs/day_01.txt") as f:
        input = [int(n[:-1]) for n in f.readlines()]
        print(part_1(input))
        print(part_2(input))
