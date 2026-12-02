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
    # Manually checked, there are no "g"s in input. Therefore the optimal route is 
    # r -> v -> b -> y -> o
    dist = input.count("r") * 6
    dist += (input.count("v") - 1) * 6 + 5
    dist += (input.count("b") - 1) * 6 + 5
    dist += (input.count("y") - 1) * 6 + 4
    dist += (input.count("o") - 1) * 6 + 5
    return dist

if __name__ == "__main__":
    with open("inputs/day_02.txt") as f:
        input = list(f.read()[:-1])
        print(part_1(input))
        print(part_2(input))