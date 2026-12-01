def includeLeastOften(id, count, mostOften):
    res = []
    
    added = False
    for i in range(0, len(mostOften)):
        id_aux, count_aux = mostOften[i]
        if count < count_aux:
            res.append((id, count))
            res.extend(mostOften[i:])
            added = True
            break
        else:
            res.append((id_aux, count_aux)) 
    
    if added:
        if len(res) > 3:
            res = res[:-1]
    else:
        if len(res) < 3:
            res.append((id, count))
                
    return res
    
def includeMostOften(id, count, mostOften):
    res = []
    
    added = False
    for i in range(0, len(mostOften)):
        id_aux, count_aux = mostOften[i]
        if count > count_aux:
            res.append((id, count))
            res.extend(mostOften[i:])
            added = True
            break
        else:
            res.append((id_aux, count_aux))   
        
    if added:
        if len(res) > 3:
            res = res[:-1]
    else:
        if len(res) < 3:
            res.append((id, count))
            
    return res

def number1_1():
    dataFile = open("data/day1.txt", "r")
    
    ids = []
    for s_line in dataFile:
        s_line = s_line.replace("\n", "")
        ids.append(s_line)
        
    mostOften = []
    leastOften = []
    s_ids = set(ids)
    for id in s_ids:
        count = ids.count(id)
        mostOften = includeMostOften(id, count, mostOften)
        leastOften = includeLeastOften(id, count, leastOften)
        
    total_mo = 1
    total_lo = 1
    for id, count in mostOften:
        total_mo *= int(id)
    for id, count in leastOften:
        total_lo *= int(id)
    
        
    print("Day 1 part 1 result is " + str(total_mo))
    print("Day 1 part 2 result is " + str(total_lo))
        
        
number1_1()