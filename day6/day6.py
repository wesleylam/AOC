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

def recordDistance(start, finish, d):
    if d < distances[start][finish]:
        distances[start][finish] = d
        distances[finish][start] = d

def bfs(start, finish, p=None):
    if p == None: p = [start]
    # print(start, finish, len(p))
    
    if len(p) >= maxLenGlobal: return maxLenGlobal
        
    if start == finish: return 0
    
    cands = connections[start]
    minDist = distances[start][finish]
    
    for cand in cands:
        if cand in p: continue
        if len(p) < 4: print(" " * len(p), start, cands, cand, finish)
            
        if cand == finish: print(" " * len(p), "CAND = FINISH", start, cand); return 1
        
        candD = bfs(cand, finish, p + [cand])
        recordDistance(cand, finish, candD)
        d = 1 + candD
        
        if d > maxLenGlobal: continue
        
        if d < minDist: 
            minDist = d
    
    
    recordDistance(start, finish, minDist)    
    return minDist

def bfs2(start, finish, p=None):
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

connections = {}
notSides = set()
sides = set()
corners = set()
distances = {}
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
    
    for fr, tos in connections.items():
        print(fr, ":", tos)
    
    squareLen = math.sqrt(len(connections))
    print(len(connections), squareLen)
    maxLenGlobal = squareLen * 2
    
    for i, ns in enumerate(notSides):
        distances[ns] = {}
        matchesCenterLen = 0
        for side in corners:
            
            nsToSideDist = bfs2(side, ns)
            distances[ns][side] = nsToSideDist
            # print("ns to side:", ns, side, nsToSideDist)
            
            if nsToSideDist == squareLen - 1: 
                matchesCenterLen += 1
                if matchesCenterLen > 4: break;
                
        if matchesCenterLen == 4: print("center is", ns); exit()
        # print(ns, matchesCenterLen, squareLen - 1)

