def part_1(input):
    waypoints = "roygbv"
    position = "r"
    distance = 0
    for w in input:
        start = waypoints.index(position)
        end = waypoints.index(w)
        moved = (end - start) % 6 if end - start != 0 else 6
        distance = distance + moved
        position = w
    return distance

def part_2(input):
    return

if __name__ == "__main__":
    with open("inputs/day_02.txt") as f:
        input = list(f.read()[:-1])
        # input = list("vvvvvv")
        print(input)
        print(part_1(input))
        pass
