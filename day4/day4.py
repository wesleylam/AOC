
colors = "roygbv"
def strReplace(s, i, r):
    return s[:i] + r + s[i+1:]

def findRepeat(line):
    for i in range(1, len(line)):
        if isRepeat(line[:i], line):
            return len(line[:i])
    
    return len(line)

def isRepeat(rep, line):
    for i, c in enumerate(line):
        
        # replace repeat str
        if rep[i % len(rep)] == '?' and c != '?':
            tempChar = rep[i % len(rep)]
            if tempChar != '?' and tempChar != c: # violation, to previous saved char
                return None
            if tempChar == '?':
                rep = strReplace(rep, i % len(rep), c)
            
        # if not ? and not equal, not repeat
        if c != '?' and rep[i % len(rep)] != c:
            return None
        
    return rep

def genCand(line, until=None):
    if len(line) == 0: return 0
    if until == None: until = len(line)
    
    for i in range(until):
        if line[i] == '?':
            minFound = len(line)
            for c in colors:
                found = genCand(line[:i] + c + line[i+1:], until=minFound)
                if found == 1: return 1
                if found != None and found < minFound: 
                    minFound = found
            return minFound
        else:
            found = findRepeat(line)
            if found != None: return found
        
    return len(line)

if __name__ == "__main__":
    print(findRepeat("bbbbbbbb"))
    print(findRepeat("o??v???y"))
    print(findRepeat("??bg?v??"))
    print(findRepeat("??b?????"))
    with open(r'./day4/input.txt') as f:
        lines = [line.strip() for line in f.readlines()]

    
    count = 0
    # for line in lines: # PART 1
    for line in ["".join(lines)]: # PART 2
        minRepCount = genCand(line)
        count += minRepCount
    print(count)