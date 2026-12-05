def isInt(iStr: str):
    try:
        int(iStr)
        return True
    except ValueError:
        return False
    
def actualEval(init, inst):
    old = init
    ## actual eval
    if isInt(inst):
        init = int(inst) if init == 0 else int(str(init) + inst)
    elif inst.startswith('*'):
        init = init * int(inst[1:])
    elif inst.startswith('/'):
        init = int(init / int(inst[1:]))
    elif "->" in inst:
        fromN, toN = inst.split("->")
        init = int(str(init).replace(fromN, toN))
    elif inst == "oct":
        init = int(f"{init:o}")
    elif inst == "bksp":
        init = int(str(init)[:-1]) if len(str(init)) > 1 else 0
    else: 
        raise Exception(f"unknown: {inst}")
    # revert
    if len(str(init)) > 4:
        init = old

    return init
    
    
def evalInst(init: int, instru: list[str]):
    for i in instru:
        init = cache[init][i]
    return init


cache = {}
if __name__ == "__main__":
    
    with open(r'./day5/input.txt') as f:
        line = f.readline()
    
    results = {}
    instructions = [(t.strip())[1:-1] for t in line.split(' ')]
    print(instructions)
    
    for k in range(10000):
        cache[k] = {}
        for i in instructions:
            cache[k][i] = actualEval(k, i)
        
    permu = [[i] for i in instructions]
    loopCount = 1
    results = set()
    while len(permu) > 0:
        p = permu.pop(0)
        r = evalInst(0, p)
        if r not in results:
            results.add(r)
            # print(len(p), len(results), sum(results))
            
            # if len(p) >= 3: continue # PART 1
            for i in instructions:
                permu.append(p + [i])
                
    print(sum(results))
        