def isSquarePart1(ri, topLeft, topRight, ls):
    diff = topRight - topLeft
    if (ri + diff) >= len(ls): return False
    return ls[ri + diff][topLeft] == '#' and ls[ri + diff][topRight] == '#'

def isSquare(i, j, ip, jp, acc=1):
    if acc == 4: return True # terminate
    if acc == 1:
        checkI = i + ip
        checkJ = j + jp
    elif acc == 2:
        checkI = i + ip
        checkJ = j - jp
    elif acc == 3:
        checkI = i - ip
        checkJ = j - jp

    ## out of range check
    if checkI < 0 \
        or checkI >= rowLen \
        or checkJ < 0 \
        or checkJ >= colLen: 
            return False
    # print((" " * (acc-1)), (i, j), (ip, jp), (checkI, checkJ), lines[checkI][checkJ])
    
    return lines[checkI][checkJ] == '#' \
        and isSquare(
            checkI, checkJ,
            jp, ip, # REVERSED
            acc + 1
        )
    

if __name__ == "__main__":
    with open(r'/home/wesley-lam/dev/aiSim/aoc/day3/input.txt') as f:
        lines = [line.strip() for line in f.readlines()]

    colLen = len(lines[0])
    rowLen = len(lines)
    count = 0
    for ri, line in enumerate(lines):
        for ci, c in enumerate(line):
            if c == '#':
                for jp in range(1, colLen - ci):
                    for ip in range(rowLen - ri):
                        if isSquare(ri, ci, ip, jp): count += 1
                
                # for j in range(ci + 1, colLen):
                    # if line[j] == '#' and isSquarePart1(ri, ci, j, lines): count += 1

    print(count)