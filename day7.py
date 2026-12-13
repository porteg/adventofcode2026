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

number7_1()


