
colors = "roygbv"
# def repeatPat(line, i, prev = ""):
#     if line == "?":
#     return

def findRepeat(line):
    for i in range(1, len(line) + 1):
        if isRepeat(line[:i], line):
            # print(i)
            return len(line[:i])
        # print(line[:i], line)
        
    raise KeyError(line)

def isRepeat(rep, line):
    for i, c in enumerate(line):
        if rep[i % len(rep)] != c:
            return False
    return True

def genCand(line):
    if len(line) == 0:
        return [""]
    if line[0] == "?":
        cands = []
        for c in colors:
            cands += [c + cand for cand in genCand(line[1:])]
        return cands
    return [line[0] + cand for cand in genCand(line[1:])] 
        

if __name__ == "__main__":
    print(findRepeat("bbbbbbbb"))
    print(isRepeat("cdcdcdcdc"[:8], "cdcdcdcdc"))
    with open(r'/home/wesley-lam/dev/aiSim/aoc/day4/input.txt') as f:
        lines = [line.strip() for line in f.readlines()]

    
    # colLen = len(lines[0])
    # rowLen = len(lines)
    count = 0
    for ri, line in enumerate(lines):
        minRepCount = len(line)
        for candidate in genCand(line):
            repCount = findRepeat(candidate)
            if candidate == "bbbbbbbb": print(candidate, repCount)
            # print(repCount)
            if repCount == 1: minRepCount = 1; break;
            if repCount < minRepCount: minRepCount = repCount
            
        # for ci, c in enumerate(line):
        # print("minRepCount", minRepCount)
        count += minRepCount
    print(count)