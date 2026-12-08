def addToConnections(k, v):
    if not isinstance(v, set): v = {v}
    if k in connections:
        connections[k] |= v.copy()
    else:
        connections[k] = v.copy()
        
    if len(connections[k]) == 2:
        corners.add(k)
    elif len(connections[k]) == 3:
        sides.add(k)
        if k in corners: corners.remove(k)
    elif len(connections[k]) == 4:
        notSides.add(k)
        if k in corners: corners.remove(k)
        if k in sides: sides.remove(k)

def bfs(start, finish, p=None):
    if p == None: p = [start]
    # print(start, finish, len(p))
    
    if len(p) >= maxLenGlobal: return maxLenGlobal
        
    if start == finish: return 0
    
    d = 1
    stack = connections[start]
    seen = set(connections[start])
    stack2 = set()
    while True:
        for cand in stack:
            if cand == finish: return d
            seen.add(cand)
            
            stack2 |= connections[cand] - seen
        
        d += 1
        stack = stack2.copy()

def possibleCoord(target = 2026):
    #1
    coord1 = (47,30)
    coord2 = (29,59)
    coord3 = (56,35)
    possible2026_1 = set()
    possible2026_2 = set()
    possible2026_3 = set()
    d1_2026 = bfs(1, target)
    d2_2026 = bfs(2, target)
    d3_2026 = bfs(3, target)
    for i in range(-d1_2026, d1_2026 + 1):
        for j in range(-d1_2026, d1_2026 + 1):
            if abs(i) + abs(j) != d1_2026: continue;
            possible2026_1.add((coord1[0] + i, coord1[1] + j))
    #2
    for i in range(-d2_2026, d2_2026 + 1):
        for j in range(-d2_2026, d2_2026 + 1):
            if abs(i) + abs(j) != d2_2026: continue;
            possible2026_2.add((coord2[0] + i, coord2[1] + j))
    #3
    for i in range(-d3_2026, d3_2026 + 1):
        for j in range(-d3_2026, d3_2026 + 1):
            if abs(i) + abs(j) != d3_2026: continue;
            possible2026_3.add((coord3[0] + i, coord3[1] + j))    

    # print(len(possible2026_1))
    # print(len(possible2026_2))
    # print(len(possible2026_3))
    return possible2026_1.intersection(possible2026_2).intersection(possible2026_3)

def distByCoord(c1, c2):
    return abs(c1[0] - c2[0]) + abs(c1[1] - c2[1])

connections = {}
notSides = set()
sides = set()
corners = set()
distances = {}
center = None
maxLenGlobal = 65535
if __name__ == "__main__":
    import math
    with open(r'./day6/input.txt') as f:
        for line in f.readlines():
            tokens = line.strip().split('-')
            f = int(tokens[0])
            tos = {int(n) for n in tokens[1].split(',')}
            addToConnections(f, tos)
            for t in tos:
                addToConnections(t, f)
    
    squareLen = math.sqrt(len(connections))
    print(len(connections), squareLen)
    maxLenGlobal = squareLen * 2
    
    # PART 1
    for i, ns in enumerate(notSides):
        distances[ns] = {}
        matchesCenterLen = 0
        for side in corners:
            
            nsToSideDist = bfs(side, ns)
            distances[ns][side] = nsToSideDist
            # print("ns to side:", ns, side, nsToSideDist)
            
            if nsToSideDist == squareLen - 1: 
                matchesCenterLen += 1
                if matchesCenterLen > 4: break;
                
        if matchesCenterLen == 4:
            center = ns
            print("center is", ns)
            break
        # print(ns, matchesCenterLen, squareLen - 1)

    ## PART 2
    center = 1657
    corners = list(corners)
    
    possibleCornerCoords = {corner: possibleCoord(corner) for corner in corners}
    for cor0 in possibleCornerCoords[corners[0]]:
        for cor1 in possibleCornerCoords[corners[1]]:
            for cor2 in possibleCornerCoords[corners[2]]:
                for cor3 in possibleCornerCoords[corners[3]]:
                    if (distByCoord(cor0, cor1) == squareLen and distByCoord(cor0, cor2) and distByCoord(cor0, cor3) == maxLenGlobal) \
                        or (distByCoord(cor0, cor1) == squareLen and distByCoord(cor0, cor3) and distByCoord(cor0, cor2) == maxLenGlobal) \
                        or (distByCoord(cor0, cor2) == squareLen and distByCoord(cor0, cor3) and distByCoord(cor0, cor1) == maxLenGlobal):
                        print("corners", cor0, cor1, cor2, cor3)
                        break

    set2026 = possibleCoord()
    
    # corners
    for (cornerId, cor) in zip(corners, (cor0, cor1, cor2, cor3)):
        d2026 = bfs(cornerId, 2026)
        temp_possible = set()
        for i in range(-d2026, d2026 + 1):
            for j in range(-d2026, d2026 + 1):
                if abs(i) + abs(j) != d2026: continue;
                temp_possible.add((cor[0] + i, cor[1] + j))
        set2026 = set2026.intersection(temp_possible)
        if len(set2026) == 1:
            print(set2026)
            exit()