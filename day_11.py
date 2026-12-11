import re

def part_1(input):
    acc = 2026
    for l in input:
        exp = l.split(" if ")
        # print(exp)
        if len(exp) == 1:
            acc = eval(exp[0][6:])
        elif len(exp) == 2:
            if eval(exp[1]):
                acc = eval(exp[0][6:])
    return acc


def merge_intervals(intervals):
    # inteervals of the form
    # [[a1, b1], [a2, b2], ...]
    intervals.sort(key = lambda x: x[0])
    i = 0
    while i < len(intervals) - 1:
        a1, b1 = intervals[i]
        a2, b2 = intervals[i + 1]
        if b1 >= a2 or a2 == b1 + 1:
            intervals[i] = (a1, b2)
            del intervals[i + 1]
        else:
            i += 1

    return intervals

def part_2(input):
    a_prev = [(2026, 2026)]
    for l in input[::-1]:
        a_next = []
        has_if = l.count(" if ") == 1
        has_plus = l.count(" + ") == 1 # TRUE => acc = acc + n
        n = int(re.search(r'-?\d+', l)[0]) 
        for a_p, b_p in a_prev:
            if has_if:
                c = int(re.search(r'-?\d+$', l)[0])
                greater_than = l.count(">") == 1
                a_n, b_n = 0, 0
                if has_plus:
                    a_n, b_n = a_p - n, b_p - n
                else:
                    a_n, b_n = n - b_p, n - a_p

                if greater_than:
                    if a_n > c:
                        # if a_n  > c, then the whole interval is greater
                        a_next.append((a_n, b_n))
                    elif b_n <= c:
                        # if b_n <= c, then none of the interval is greater
                        # so nothing gets added
                        pass
                    else:
                        # part of the interval is in
                        a_next.append((c + 1, b_n))
                else:
                    if b_n < c:
                        a_next.append((a_n, b_n))
                    elif a_n >= c:
                        pass
                    else:
                        a_next.append((a_n, c-1))
                
                # the same logic applies when the condition is NOT satisfied
                # in which case the logic is reversed ie acc < c becomees acc >= c
                a_n, b_n = a_p, b_p
                if greater_than:
                    if b_n <= c:
                        a_next.append((a_n, b_n))
                    elif a_n > c:
                        pass
                    else:
                        a_next.append((a_n, c))
                else:
                    if a_n >= c:
                        a_next.append((a_n, b_n))
                    elif b_n < c:
                        pass
                    else:
                        a_next.append((c, b_n))


            else:
                # no if statement
                a_n, b_n = 0, 0
                if has_plus:
                    a_n, b_n = a_p - n, b_p - n
                else:
                    a_n, b_n = n - b_p, n - a_p
                a_next.append((a_n, b_n))

        a_prev = a_next
        merge_intervals(a_prev)
    return sum(b - a + 1 for a, b in a_prev)

if __name__ == "__main__":
    with open("inputs/day_11.txt") as f:
        input = f.read().splitlines()
        print(part_1(input))
        print(part_2(input))
