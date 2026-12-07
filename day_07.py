from z3 import Solver, Real
import re

def part_1(input, coord="SHOVEL"):
    instructions = {l.split(" is ")[0]: l.split(" is ")[1] for l in input}

    def find_coord(x):
        ins = instructions[x]

        if ins.startswith("at "):
            return [int(n) for n in ins[3:].split(",")]

        if ins.startswith("between "):
            l1, l2 = ins[8:].split(" and ")
            i1, i2 = find_coord(l1), find_coord(l2)
            dx, dy = i1[0] - i2[0], i1[1] - i2[1]
            return [i2[0] + (dx / 2), i2[1] + (dy/2)]

        d, l = ins.split(" from ")
        d = [int(n) for n in d.split(",")]
        i = find_coord(l)
        return [d[0] + i[0], d[1] + i[1]]

    return find_coord(coord)

def part_2(input):
    # there are 3 kinds of statements
    # JT is at 12301,13699
    # KPHJ is +16,+376 from TDMDH
    # KRW is between QMTB and PQG

    # is at
    # this is equivalent to 
    # JT_x = 12301, JT_y = 13699

    # from
    # equivalent to KPHJ_x = 16 +TDMDH_x
    # KPHJ_y = 376 + TDMDH_y

    # between
    # equivalent to
    # KRW_x = PQG_x + (QMTB_x - PQG_x)/2
    # KRW_y = PQG_y + (QMTB_y - PQG_y)/2

    # we first make a set of all the variables
    vars = {}
    for l in input:
        m = re.findall(r'[A-Z]+', l)
        for v in m:
            # spent so long stuck because I used Int() instead of Real()
            vars[f'{v}_x'] = Real(f'{v}_x')
            vars[f'{v}_y'] = Real(f'{v}_y')

    eqs = []
    # now construct equations
    for l in input:
        v = re.findall(r'[A-Z]+', l)
        if len(v) == 1:
            # is at
            v_x, v_y = vars[f'{v[0]}_x'], vars[f'{v[0]}_y']
            n_x, n_y = re.findall(r'[\+\-]*\d+', l)
            eqs = eqs + [v_x == n_x, v_y == n_y]

        elif len(v) == 2:
            # from
            v1_x, v1_y = vars[f'{v[0]}_x'], vars[f'{v[0]}_y']
            v2_x, v2_y = vars[f'{v[1]}_x'], vars[f'{v[1]}_y']
            n_x, n_y = re.findall(r'[\+\-]\d+', l)
            eqs = eqs + [v1_x == n_x + v2_x, v1_y == n_y + v2_y]

        else:
            # between
            v1_x, v1_y = vars[f'{v[0]}_x'], vars[f'{v[0]}_y']
            v2_x, v2_y = vars[f'{v[1]}_x'], vars[f'{v[1]}_y']
            v3_x, v3_y = vars[f'{v[2]}_x'], vars[f'{v[2]}_y']
            eqs = eqs + [
                v1_x == v3_x + (v2_x - v3_x) / 2,
                v1_y == v3_y + (v2_y - v3_y) / 2
            ]

    # and now let z3 do the magic
    solution = Solver()
    solution.add(eqs)
    print(solution.check())
    m = solution.model()

    return f'({m[vars["X_x"]]},{m[vars["X_y"]]})'

if __name__ == "__main__":
    with open("inputs/day_07.txt") as f:
        input = f.read().splitlines()
        print(part_1(input))
        print(part_2(input))