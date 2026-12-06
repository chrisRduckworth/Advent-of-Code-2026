from collections import defaultdict

def build_graph(input):
    g = defaultdict(set)
    for a1, l in input.items():
        for a2 in l:
            g[a1].add(a2)
            g[a2].add(a1)

    return g

def get_edge_dists(g):
    edge_dist = {0: {n for n, c in g.items() if len(c) <= 3}} # includes corners

    queue = set()
    for n in edge_dist[0]:
        for n2 in g[n]:
            if n2 not in edge_dist[0]:
                queue.add(n2)

    dist = 1
    next_queue = set()
    while len(queue) > 0:
        edge_dist[dist] = set()
        for n in queue:
            edge_dist[dist].add(n)
            for n2 in g[n]:
                if n2 not in queue and n2 not in edge_dist[dist-1]:
                    next_queue.add(n2)

        dist = dist + 1
        queue = next_queue
        next_queue = set()

    return edge_dist

def dihedral_4(grid):
    rotation_1 = {n * 1j: c for n, c in grid.items()}
    rotation_2 = {n * -1: c for n, c in grid.items()}
    rotation_3 = {n * -1j: c for n, c in grid.items()}
    reflect_1 = {n.conjugate(): c for n, c in grid.items()}
    reflect_2 = {n * 1j: c for n, c in reflect_1.items()}
    reflect_3 = {n * -1: c for n, c in reflect_1.items()}
    reflect_4 = {n * -1j: c for n, c in reflect_1.items()}
    group = [grid, rotation_1, rotation_2, rotation_3, reflect_1, reflect_2, reflect_3, reflect_4]
    return group 

def part_1(input):
    g = build_graph(input)
    edge_dist = get_edge_dists(g)
    return edge_dist[max(edge_dist)]


def part_2(input):
    g = build_graph(input)
    
    # construct grid by starting at bottom left,
    # in each direction find the nodes that have been located
    # for those find which nodes those are meant to connect to
    # then intersect all those to find the correct value

    grid = {}
    corners = [n for n, c in g.items() if len(c) == 2]
    first_edges = list(g[corners[0]])
    bottom_left = -20 - 20j
    grid[bottom_left] = corners[0]
    grid[bottom_left + 1] = first_edges[0]
    grid[bottom_left + 1j] = first_edges[1]
    queue = [bottom_left + 1 + 1j, bottom_left + 2, bottom_left + 2j]
    while len(queue) > 0:
        coord = queue.pop(0)
        adj = []
        for dir in [1, 1j, -1, -1j]:
            if coord + dir in grid:
                # there is a node in that adjacent spot
                adj.append(grid[coord + dir])
        # now just intersect all the possible values
        # and subtract those already found
        vals = g[adj[0]]
        for n in adj:
            vals = vals & g[n]
        vals = vals - {n for n in grid.values()}
        if len(vals) == 1:
            grid[coord] = vals.pop()
            for dir in [1, 1j, -1, -1j]:
                if coord + dir not in grid and abs((coord + dir).real) <= 20 and abs((coord + dir).imag) <= 20:
                    queue.append(coord + dir)


    # create all possible reflections and rotations
    # (i.e. the dihedral group 4)
    d4_group = dihedral_4(grid)

    # check coords
    for g in d4_group:
        inverse = {c: n for n, c in g.items()}
        coord_1 = inverse[1]
        coord_2 = inverse[2]
        coord_3 = inverse[3]
        d = 47 + 30j - coord_1
        # check coord 2 and 3
        if coord_2 + d == 29 + 59j and coord_3 + d == 56+35j:
            # matched, so now just need to adjust 2026 by d
            return inverse[2026] + d

if __name__ == "__main__":
    with open("inputs/day_06.txt") as f:
        input = f.read().splitlines()
        parsed = {int(l.split("-")[0]): [int(n) for n in l.split("-")[1].split(",")] for l in input}
        print(part_1(parsed))
        print(part_2(parsed))
