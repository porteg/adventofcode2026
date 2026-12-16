from z3 import Real, Solver, sat

def number7_1():
    dataFile = open("data/day7.txt", "r")
    positions = dict()
    rules = dict()

    for s_line in dataFile:
        s_line = s_line.replace("\n", "")
        aux = s_line.split(" ")
        if "at" in aux:
            positions[aux[0]] = aux[-1]
        elif "between" in aux:
            rules[aux[0]] = ("B", aux[-3], aux[-1]) # ('B', POS1, POS2)
        else: #from
            rules[aux[0]] = ("F", aux[-1], aux[-3]) # ('F', POS, 'a,b')

    pending = ['SHOVEL']
    while len(pending) > 0:
        variable = pending.pop(-1)
        if variable in positions.keys():
            continue

        type, a, b = rules[variable]        
        if type == "B":
            if a in positions.keys() and b in positions.keys():
                positions[variable] = getPositionBetween(positions[a], positions[b])
            else:
                pending.append(variable)
                if not a in positions.keys():
                    pending.append(a)
                if not b in positions.keys():
                    pending.append(b)
        else: # F
            if a in positions.keys():
                positions[variable] = getPositionFrom(positions[a], b)
            else:
                pending.append(variable)                
                pending.append(a)

    print("Day 7 part 1 result " + positions["SHOVEL"])    

def getPositionBetween(coordA, coordB):
    aux_coordA = coordA.split(",")
    aux_coordB = coordB.split(",")

    dif_x = abs(int(aux_coordA[0]) - int(aux_coordB[0])) // 2
    dif_y = abs(int(aux_coordA[1]) - int(aux_coordB[1])) // 2

    if int(aux_coordA[0]) > int(aux_coordB[0]):
        x = int(aux_coordB[0]) + dif_x
    else:
        x = int(aux_coordA[0]) + dif_x

    if int(aux_coordA[1]) > int(aux_coordB[1]):
        y = int(aux_coordB[1]) + dif_y
    else:
        y = int(aux_coordA[1]) + dif_y

    return str(x) + "," + str(y)

def getPositionFrom(coords, offset):
    aux_offset = offset.split(",")
    aux_coords = coords.split(",")

    x = int(aux_coords[0]) + int(aux_offset[0])
    y = int(aux_coords[1]) + int(aux_offset[1])

    return str(x) + "," + str(y)

def fromRule(p1, p2, dx, dy):
    return [
        p1[0] == p2[0] + dx,
        p1[1] == p2[1] + dy
    ]
    
def betweenRule(p1, p2, midle):
    return [
        2 * midle[0] == p1[0] + p2[0],
        2 * midle[1] == p1[1] + p2[1],
    ]
    
def point(node):
    return Real(f"{node}_x"), Real(f"{node}_y")

def number7_2():
    s = Solver()
     
    dataFile = open("data/day7.txt", "r")
    for s_line in dataFile:
        s_line = s_line.replace("\n", "")
        aux = s_line.split(" ")
        if "at" in aux:
            p = point(aux[0])
            coords = aux[-1].split(",")
            s.add(p[0] == int(coords[0]), p[1] == int(coords[1]))
        elif "between" in aux:
            p1 = point(aux[-3])
            p2 = point(aux[-1])
            pointMiddle = point(aux[0])
            s.add(betweenRule(p1, p2, pointMiddle))
        else: #from
            p1 = point(aux[0])
            p2 = point(aux[-1])
            coords = aux[-3].split(",")
            s.add(fromRule(p1, p2, int(coords[0]), int(coords[1])))
        
    if s.check() == sat:
        m = s.model()
        print("Day 7, part 2 the result is X = ", (m[Real("X_x")].as_decimal(4), m[Real("X_y")].as_decimal(4)))    
    
number7_1()
number7_2()

