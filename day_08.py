import math

def part_1(input):
    seed = input[0][6:]
    start = int(input[1][16:])
    length = int(input[2][17:])
    
    s = seed
    i = 0
    while len(s) < start + length:
        s = s + s[i:2*i+1][::-1] 
        i = i + 1
    password = s[start - 1: start - 1 + length]
    return password

def part_2(input):
    seed = input[0][6:]
    start = int(input[1][16:]) + 100000000000000
    length = int(input[2][17:])
    
    # essentially you reverse the algorithm
    # which took me way too long to try because i'm dumb
    # I'll blame it on my cold

    # a brief explanation

    # the start index of step s is s(s-1)/2 + 8 
    # (because it's length is triangle numbers + 8)
    # so find s by solving that and floor it

    # end index t is start index + s

    # source of end of s is s - 1
    # and add difference between between j and t

    password = ""

    for i in range(length):
        # j is the current index of the letter we're finding
        j = start - 1 + i
        while j >= len(seed):
            c = 2 * (j - len(seed)) # formula for which step we're in is floor(s^2 - s - c)
            s = math.floor(0.5 * (1 + math.sqrt(1 + 4 * c))) # step is s
            t = (s + 1) * s * 0.5 + len(seed) - 1 # ending index of step s
            j = s - 1 + t - j # source index of j

        password = password + seed[int(j)]
        
    return password

if __name__ == "__main__":
    with open("inputs/day_08.txt") as f:
        input = f.read().splitlines()
        print(part_1(input))
        print(part_2(input))
