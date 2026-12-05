
cache = {}

def isInt(iStr: str):
    try:
        int(iStr)
        return True
    except ValueError:
        return False
    
def evalInst(init: int, instru: list[str]):
    for inst in instru:        
        old = init
        if (old, inst) in cache:
            init = cache[(old, inst)]
            continue
        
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

        cache[(old, inst)] = init
    return init

if __name__ == "__main__":
    with open(r'./day5/input_ex.txt') as f:
        line = f.readline()
    
    results = {}
    instructions = [(t.strip())[1:-1] for t in line.split(' ')]
    print(instructions)
    for inst1 in instructions:
        results[evalInst(0, [inst1])] = [inst1]
        for inst2 in instructions:
            results[evalInst(0, [inst1, inst2])] = [inst1, inst2]
            for inst3 in instructions:
                results[evalInst(0, [inst1, inst2, inst3])] = [inst1, inst2, inst3]
    

    for r, ins in results.items():
        print(r, ins)
    print(sum(results.keys()))