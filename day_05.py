def append(display, A):
    # [A]
    return display * 10 + A

def multiply(display, A):
    # [*A]
    return display * A

def divide(display, A):
    # [/A]
    return display // A

def replace(display, A, B):
    # [A->B]
    s = str(display).replace(str(A), str(B))
    return int(s)

def octal(display):
    # [oct]
    return int(oct(display)[2:])

def bksp(display):
    # [bksp]
    return display // 10

def press(display, button):
    # noting that input is only single digits
    if len(button) == 3:
        # [A]
        return append(display, int(button[1]))

    if len(button) == 4:
        if button[1] == "*":
            # [*A]
            return multiply(display, int(button[2]))
        else:
            # [/A]
            return divide(display, int(button[2]))

    if button == "[oct]":
        # [oct]
        return octal(display)

    if button == "[bksp]":
        # bksp
        return bksp(display)

    return replace(display, int(button[1]), int(button[-2]))



def part_1(buttons):
    results = {0}

    for b1 in buttons:
        display_1 = 0
        display_1 = press(display_1, b1)
        results.add(display_1)
        for b2 in buttons:
            display_2 = press(display_1, b2)
            results.add(display_2)
            for b3 in buttons:
                display_3 = press(display_2, b3)
                results.add(display_3)
    
    return sum(results)

def part_2(buttons):
    # i smell dfs
    results = set()
    queue = [(0, buttons[0])]
    # i changed my input so that an instruction that changes 0
    # comes first. otherwise it stops immediately.
    # i could write something to auto detect and make sure it doesn't
    # get stuck but if it ain't broke don't fix it
    while len(queue) > 0:
        display, button = queue.pop()
        results.add(display)
        display = press(display, button)
        if display < 10000 and display not in results:
            for b in buttons:
                queue.append((display, b))
    return sum(results)

if __name__ == "__main__":
    with open("inputs/day_05.txt") as f:
        input = f.read()[:-1].split(" ")
        print(part_1(input))
        print(part_2(input))
